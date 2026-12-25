// Independent C++17 evaluators for the exchangeable RNT star compliance.
//
// This file deliberately does not link Lean or reuse generated Lean code.  It
// implements four algorithms with one common, explicitly ordered output:
// every occupation tuple (a0,a1,a2,a3), where a0+...+a3=n.  The dense path
// first constructs all 4^n tensor words; the generic occupation path uses all
// choose(n+3,3) invariant coordinates; the rank-aware path computes the
// choose(n+2,2) radial classes and expands them to the same occupation output.

#include <algorithm>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <iomanip>
#include <iostream>
#include <limits>
#include <map>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>
#include <sys/resource.h>

namespace rnt_star {

using Clock = std::chrono::steady_clock;
using Count = std::uint64_t;

struct Occupation {
  int a0;
  int a1;
  int a2;
  int a3;
};

template <bool Enabled>
struct Counter;

template <>
struct Counter<true> {
  std::map<std::string, Count> values;

  void add(const char* name, Count amount = 1) {
    values[name] += amount;
  }
};

template <>
struct Counter<false> {
  void add(const char*, Count = 1) {}
};

template <bool CountOperations>
struct Evaluation {
  std::vector<double> coefficients;
  Counter<CountOperations> counter;
  Count internal_coordinates = 0;
  Count radial_classes = 0;
  Count coefficient_storage_bytes = 0;
  Count working_state_bytes = 0;
  Count returned_output_bytes = 0;
  bool working_state_aliases_output = false;
  double internal_scaled_residual = 0.0;
  double reverse_permutation_difference = 0.0;
  double cycle_permutation_difference = 0.0;
  double dense_orbit_spread = 0.0;
  Count dense_vector_fnv1a64 = 0;
};

Count choose(Count n, Count k) {
  if (k > n) {
    return 0;
  }
  k = std::min(k, n - k);
  Count answer = 1;
  for (Count i = 1; i <= k; ++i) {
    if (answer > std::numeric_limits<Count>::max() / (n - k + i)) {
      throw std::overflow_error("binomial coefficient does not fit uint64");
    }
    answer *= n - k + i;
    answer /= i;
  }
  return answer;
}

Count power4(int n) {
  if (n < 0 || n > 31) {
    throw std::invalid_argument("4^n does not fit the supported uint64 index");
  }
  return Count{1} << (2 * n);
}

std::vector<Occupation> occupation_order(int n) {
  std::vector<Occupation> result;
  result.reserve(static_cast<std::size_t>(choose(static_cast<Count>(n) + 3, 3)));
  // This order is part of the executable protocol.  It is recurrence-friendly
  // and independent of Lean's non-contractual Fintype enumeration order.
  for (int m = 0; m <= n; ++m) {
    for (int r = 0; r <= m; ++r) {
      for (int a1 = 0; a1 <= m - r; ++a1) {
        const int a2 = m - r - a1;
        result.push_back(Occupation{n - m, a1, a2, r});
      }
    }
  }
  return result;
}

std::size_t table_key(int n, int m, int r, int a1) {
  const std::size_t side = static_cast<std::size_t>(n + 1);
  return (static_cast<std::size_t>(m) * side + static_cast<std::size_t>(r)) * side
         + static_cast<std::size_t>(a1);
}

std::vector<int> occupation_index(int n, const std::vector<Occupation>& order) {
  const std::size_t side = static_cast<std::size_t>(n + 1);
  std::vector<int> index(side * side * side, -1);
  for (std::size_t i = 0; i < order.size(); ++i) {
    const Occupation& a = order[i];
    const int m = n - a.a0;
    index[table_key(n, m, a.a3, a.a1)] = static_cast<int>(i);
  }
  return index;
}

Count representative_word(const Occupation& a) {
  Count code = 0;
  int position = a.a0;
  for (int j = 0; j < a.a1; ++j, ++position) {
    code |= Count{1} << (2 * position);
  }
  for (int j = 0; j < a.a2; ++j, ++position) {
    code |= Count{2} << (2 * position);
  }
  for (int j = 0; j < a.a3; ++j, ++position) {
    code |= Count{3} << (2 * position);
  }
  return code;
}

Count permute_word(Count code, const std::vector<int>& destination) {
  Count result = 0;
  for (std::size_t source = 0; source < destination.size(); ++source) {
    const Count digit = (code >> (2 * source)) & Count{3};
    result |= digit << (2 * static_cast<std::size_t>(destination[source]));
  }
  return result;
}

double scaled_residual(double lhs, double rhs, double term_scale) {
  return std::abs(lhs - rhs) / std::max(1.0, std::abs(rhs) + term_scale);
}

template <bool CountOperations, bool Diagnostics>
Evaluation<CountOperations> evaluate_dense(
    int n,
    const std::vector<Occupation>& order) {
  if (n > 13) {
    throw std::invalid_argument("dense evaluator is capped at n=13 to bound memory");
  }
  Evaluation<CountOperations> result;
  const Count words = power4(n);
  result.internal_coordinates = words;
  result.radial_classes = choose(static_cast<Count>(n) + 2, 2);

  const double d0 = 0.5 * static_cast<double>(n + 2);
  const double scale = -0.25 / d0;
  result.counter.add("real_div", 2);
  std::vector<double> dense(static_cast<std::size_t>(words), 0.0);
  dense[0] = 1.0 / d0;
  result.counter.add("coordinate_writes");
  if constexpr (Diagnostics) {
    const double base_lhs = d0 * dense[0];
    result.internal_scaled_residual = scaled_residual(base_lhs, 1.0, std::abs(base_lhs));
  }

  for (Count code = 1; code < words; ++code) {
    double predecessor_sum = 0.0;
    double predecessor_abs = 0.0;
    for (int factor = 0; factor < n; ++factor) {
      const int shift = 2 * factor;
      const Count place = Count{1} << shift;
      const Count digit = (code >> shift) & Count{3};
      if (digit == 1) {
        const double value = dense[static_cast<std::size_t>(code - place)];
        predecessor_sum += value;
        if constexpr (Diagnostics) {
          predecessor_abs += std::abs(value);
        }
        result.counter.add("predecessor_terms");
        result.counter.add("coordinate_reads");
        result.counter.add("real_add");
      } else if (digit == 2) {
        const double value = dense[static_cast<std::size_t>(code - 2 * place)];
        predecessor_sum += value;
        if constexpr (Diagnostics) {
          predecessor_abs += std::abs(value);
        }
        result.counter.add("predecessor_terms");
        result.counter.add("coordinate_reads");
        result.counter.add("real_add");
      } else if (digit == 3) {
        const Count predecessors[3] = {code - 3 * place, code - 2 * place, code - place};
        for (Count predecessor : predecessors) {
          const double value = dense[static_cast<std::size_t>(predecessor)];
          predecessor_sum += value;
          if constexpr (Diagnostics) {
            predecessor_abs += std::abs(value);
          }
          result.counter.add("predecessor_terms");
          result.counter.add("coordinate_reads");
          result.counter.add("real_add");
        }
      }
    }
    const double coefficient = scale * predecessor_sum;
    dense[static_cast<std::size_t>(code)] = coefficient;
    result.counter.add("real_mul");
    result.counter.add("coordinate_writes");
    if constexpr (Diagnostics) {
      const double lhs = d0 * coefficient + 0.25 * predecessor_sum;
      const double denominator = std::abs(d0 * coefficient) + 0.25 * predecessor_abs;
      result.internal_scaled_residual = std::max(
          result.internal_scaled_residual, scaled_residual(lhs, 0.0, denominator));
    }
  }

  if constexpr (Diagnostics) {
    Count hash = 1469598103934665603ULL;
    for (double coefficient : dense) {
      if (!std::isfinite(coefficient)) {
        throw std::runtime_error("dense evaluator produced NaN or infinity");
      }
      Count bits = 0;
      static_assert(sizeof(bits) == sizeof(coefficient), "binary64 size mismatch");
      std::memcpy(&bits, &coefficient, sizeof(bits));
      for (int byte = 0; byte < 8; ++byte) {
        hash ^= (bits >> (8 * byte)) & Count{0xff};
        hash *= 1099511628211ULL;
      }
    }
    result.dense_vector_fnv1a64 = hash;
  }

  result.coefficients.reserve(order.size());
  for (const Occupation& a : order) {
    result.coefficients.push_back(dense[static_cast<std::size_t>(representative_word(a))]);
    result.counter.add("output_materializations");
    result.counter.add("coordinate_reads");
    result.counter.add("coordinate_writes");
  }
  result.working_state_bytes = static_cast<Count>(dense.capacity()) * sizeof(double);
  result.returned_output_bytes =
      static_cast<Count>(result.coefficients.capacity()) * sizeof(double);
  result.coefficient_storage_bytes = result.working_state_bytes + result.returned_output_bytes;

  if constexpr (Diagnostics) {
    std::vector<int> reverse(static_cast<std::size_t>(n));
    std::vector<int> cycle(static_cast<std::size_t>(n));
    for (int i = 0; i < n; ++i) {
      reverse[static_cast<std::size_t>(i)] = n - 1 - i;
      cycle[static_cast<std::size_t>(i)] = i;
    }
    if (n >= 3) {
      cycle[0] = 1;
      cycle[1] = 2;
      cycle[2] = 0;
    }
    for (Count code = 0; code < words; ++code) {
      const double value = dense[static_cast<std::size_t>(code)];
      int counts[4] = {0, 0, 0, 0};
      for (int factor = 0; factor < n; ++factor) {
        ++counts[(code >> (2 * factor)) & Count{3}];
      }
      const Occupation orbit{counts[0], counts[1], counts[2], counts[3]};
      result.dense_orbit_spread = std::max(
          result.dense_orbit_spread,
          std::abs(value - dense[static_cast<std::size_t>(representative_word(orbit))]));
      const Count reversed = permute_word(code, reverse);
      result.reverse_permutation_difference = std::max(
          result.reverse_permutation_difference,
          std::abs(value - dense[static_cast<std::size_t>(reversed)]));
      if (n >= 3) {
        const Count cycled = permute_word(code, cycle);
        result.cycle_permutation_difference = std::max(
            result.cycle_permutation_difference,
            std::abs(value - dense[static_cast<std::size_t>(cycled)]));
      }
    }
  }
  return result;
}

template <bool CountOperations>
Evaluation<CountOperations> evaluate_occupation(
    int n, const std::vector<Occupation>& order) {
  Evaluation<CountOperations> result;
  result.internal_coordinates = static_cast<Count>(order.size());
  result.radial_classes = choose(static_cast<Count>(n) + 2, 2);
  result.working_state_aliases_output = true;
  result.coefficients.assign(order.size(), 0.0);
  const std::vector<int> index = occupation_index(n, order);
  const double d0 = 0.5 * static_cast<double>(n + 2);
  const double scale = -0.25 / d0;
  result.counter.add("real_div", 2);

  auto coefficient = [&](int m, int r, int a1) -> double {
    if (m < 0 || r < 0 || r > m || a1 < 0 || a1 > m - r) {
      throw std::logic_error("invalid predecessor in occupation recurrence");
    }
    const int position = index[table_key(n, m, r, a1)];
    if (position < 0) {
      throw std::logic_error("missing occupation predecessor");
    }
    result.counter.add("coordinate_reads");
    return result.coefficients[static_cast<std::size_t>(position)];
  };

  for (std::size_t position = 0; position < order.size(); ++position) {
    const Occupation& a = order[position];
    const int m = n - a.a0;
    const int r = a.a3;
    if (m == 0) {
      result.coefficients[position] = 1.0 / d0;
      result.counter.add("coordinate_writes");
      continue;
    }
    double sum = 0.0;
    auto add_weighted = [&](int multiplicity, int pm, int pr, int pa1) {
      if (multiplicity == 0) {
        return;
      }
      sum += static_cast<double>(multiplicity) * coefficient(pm, pr, pa1);
      result.counter.add("predecessor_terms");
      result.counter.add("real_mul");
      result.counter.add("real_add");
    };
    add_weighted(a.a1, m - 1, r, a.a1 - 1);
    add_weighted(a.a2, m - 1, r, a.a1);
    add_weighted(r, m - 1, r - 1, a.a1);
    add_weighted(r, m, r - 1, a.a1);
    add_weighted(r, m, r - 1, a.a1 + 1);
    result.coefficients[position] = scale * sum;
    result.counter.add("real_mul");
    result.counter.add("coordinate_writes");
  }
  result.counter.add("output_materializations", static_cast<Count>(order.size()));
  result.working_state_bytes =
      static_cast<Count>(result.coefficients.capacity()) * sizeof(double);
  result.returned_output_bytes = result.working_state_bytes;
  result.coefficient_storage_bytes = result.working_state_bytes;
  return result;
}

std::size_t radial_index(int m, int r) {
  return static_cast<std::size_t>(m * (m + 1) / 2 + r);
}

template <bool CountOperations>
Evaluation<CountOperations> evaluate_rank(
    int n, const std::vector<Occupation>& order) {
  Evaluation<CountOperations> result;
  const Count radial_count = choose(static_cast<Count>(n) + 2, 2);
  result.internal_coordinates = radial_count;
  result.radial_classes = radial_count;
  std::vector<double> radial(static_cast<std::size_t>(radial_count), 0.0);
  const double d0 = 0.5 * static_cast<double>(n + 2);
  const double scale = -0.25 / d0;
  result.counter.add("real_div", 2);

  for (int m = 0; m <= n; ++m) {
    for (int r = 0; r <= m; ++r) {
      const std::size_t target = radial_index(m, r);
      if (m == 0) {
        radial[target] = 1.0 / d0;
        result.counter.add("coordinate_writes");
        continue;
      }
      double sum = 0.0;
      auto add_weighted = [&](int multiplicity, int pm, int pr) {
        if (multiplicity == 0) {
          return;
        }
        sum += static_cast<double>(multiplicity) * radial[radial_index(pm, pr)];
        result.counter.add("predecessor_terms");
        result.counter.add("coordinate_reads");
        result.counter.add("real_mul");
        result.counter.add("real_add");
      };
      add_weighted(m - r, m - 1, r);
      add_weighted(r, m - 1, r - 1);
      add_weighted(2 * r, m, r - 1);
      radial[target] = scale * sum;
      result.counter.add("real_mul");
      result.counter.add("coordinate_writes");
    }
  }

  result.coefficients.reserve(order.size());
  for (const Occupation& a : order) {
    result.coefficients.push_back(radial[radial_index(n - a.a0, a.a3)]);
    result.counter.add("output_materializations");
    result.counter.add("coordinate_reads");
    result.counter.add("coordinate_writes");
  }
  result.working_state_bytes = static_cast<Count>(radial.capacity()) * sizeof(double);
  result.returned_output_bytes =
      static_cast<Count>(result.coefficients.capacity()) * sizeof(double);
  result.coefficient_storage_bytes = result.working_state_bytes + result.returned_output_bytes;
  return result;
}

template <bool CountOperations>
Evaluation<CountOperations> evaluate_closed(
    int n, const std::vector<Occupation>& order) {
  Evaluation<CountOperations> result;
  const Count radial_count = choose(static_cast<Count>(n) + 2, 2);
  result.internal_coordinates = radial_count;
  result.radial_classes = radial_count;
  std::vector<double> radial(static_cast<std::size_t>(radial_count), 0.0);
  const double prefactor = 2.0 / static_cast<double>(n + 2);
  const double q = -1.0 / (2.0 * static_cast<double>(n + 2));
  result.counter.add("real_div", 2);

  double q_to_m = 1.0;
  double m_factorial = 1.0;
  for (int m = 0; m <= n; ++m) {
    if (m > 0) {
      q_to_m *= q;
      m_factorial *= static_cast<double>(m);
      result.counter.add("real_mul", 2);
    }
    for (int r = 0; r <= m; ++r) {
      double term = q_to_m * m_factorial;
      double sum = term;
      result.counter.add("closed_form_terms");
      result.counter.add("real_mul");
      for (int ell = 0; ell < r; ++ell) {
        term *= static_cast<double>(r - ell);
        term /= static_cast<double>(ell + 1);
        term *= q;
        term *= static_cast<double>(m + ell + 1);
        sum += term;
        result.counter.add("closed_form_terms");
        result.counter.add("real_mul", 3);
        result.counter.add("real_div");
        result.counter.add("real_add");
      }
      radial[radial_index(m, r)] = prefactor * sum;
      result.counter.add("real_mul");
      result.counter.add("coordinate_writes");
    }
  }

  result.coefficients.reserve(order.size());
  for (const Occupation& a : order) {
    result.coefficients.push_back(radial[radial_index(n - a.a0, a.a3)]);
    result.counter.add("output_materializations");
    result.counter.add("coordinate_reads");
    result.counter.add("coordinate_writes");
  }
  result.working_state_bytes = static_cast<Count>(radial.capacity()) * sizeof(double);
  result.returned_output_bytes =
      static_cast<Count>(result.coefficients.capacity()) * sizeof(double);
  result.coefficient_storage_bytes = result.working_state_bytes + result.returned_output_bytes;
  return result;
}

template <bool CountOperations, bool Diagnostics>
Evaluation<CountOperations> evaluate(
    const std::string& algorithm,
    int n,
    const std::vector<Occupation>& order) {
  if (algorithm == "dense") {
    return evaluate_dense<CountOperations, Diagnostics>(n, order);
  }
  if (algorithm == "occupation") {
    return evaluate_occupation<CountOperations>(n, order);
  }
  if (algorithm == "rank") {
    return evaluate_rank<CountOperations>(n, order);
  }
  if (algorithm == "closed") {
    return evaluate_closed<CountOperations>(n, order);
  }
  throw std::invalid_argument("algorithm must be dense, occupation, rank, or closed");
}

double fingerprint(const std::vector<double>& values) {
  double total = 0.0;
  for (std::size_t i = 0; i < values.size(); ++i) {
    total += values[i] * static_cast<double>((i % 17) + 1);
  }
  return total;
}

volatile double timing_sink = 0.0;

using TimedEvaluator = Evaluation<false> (*)(
    int, const std::vector<Occupation>&);

TimedEvaluator resolve_timed_evaluator(const std::string& algorithm) {
  if (algorithm == "dense") {
    return &evaluate_dense<false, false>;
  }
  if (algorithm == "occupation") {
    return &evaluate_occupation<false>;
  }
  if (algorithm == "rank") {
    return &evaluate_rank<false>;
  }
  if (algorithm == "closed") {
    return &evaluate_closed<false>;
  }
  throw std::invalid_argument("algorithm must be dense, occupation, rank, or closed");
}

struct BatchMeasurement {
  Count nanoseconds;
  double checksum;
};

BatchMeasurement measure_batch(
    TimedEvaluator evaluator,
    int n,
    const std::vector<Occupation>& order,
    Count batch) {
  const auto start = Clock::now();
  double checksum = 0.0;
  for (Count repetition = 0; repetition < batch; ++repetition) {
    Evaluation<false> value = evaluator(n, order);
    checksum += fingerprint(value.coefficients);
  }
  timing_sink = timing_sink + checksum;
  const auto finish = Clock::now();
  const Count elapsed = static_cast<Count>(
      std::chrono::duration_cast<std::chrono::nanoseconds>(finish - start).count());
  return BatchMeasurement{elapsed, checksum};
}

Count calibrate_batch(
    TimedEvaluator evaluator,
    int n,
    const std::vector<Occupation>& order,
    Count target_nanoseconds) {
  Count batch = 1;
  for (;;) {
    const BatchMeasurement measurement = measure_batch(evaluator, n, order, batch);
    if (measurement.nanoseconds >= target_nanoseconds || batch >= (Count{1} << 24)) {
      return batch;
    }
    batch *= 2;
  }
}

void print_evaluation(int n, const std::string& algorithm) {
  const std::vector<Occupation> order = occupation_order(n);
  Evaluation<true> value = evaluate<true, true>(algorithm, n, order);
  std::cout << "protocol\trnt-star-cpp-evaluation-v1\n";
  std::cout << "n\t" << n << "\n";
  std::cout << "algorithm\t" << algorithm << "\n";
  std::cout << "coordinate_count\t" << order.size() << "\n";
  std::cout << "internal_coordinate_count\t" << value.internal_coordinates << "\n";
  std::cout << "radial_class_count\t" << value.radial_classes << "\n";
  std::cout << "coefficient_storage_bytes\t" << value.coefficient_storage_bytes << "\n";
  std::cout << "working_state_bytes\t" << value.working_state_bytes << "\n";
  std::cout << "returned_output_bytes\t" << value.returned_output_bytes << "\n";
  std::cout << "working_state_aliases_output\t"
            << (value.working_state_aliases_output ? "true" : "false") << "\n";
  struct rusage usage {};
  if (getrusage(RUSAGE_SELF, &usage) != 0) {
    throw std::runtime_error("getrusage failed");
  }
#if defined(__APPLE__)
  std::cout << "process_peak_rss_bytes\t" << static_cast<Count>(usage.ru_maxrss) << "\n";
  std::cout << "rss_measurement_method\tgetrusage.RUSAGE_SELF.ru_maxrss-bytes\n";
#else
  std::cout << "process_peak_rss_bytes\t"
            << static_cast<Count>(usage.ru_maxrss) * Count{1024} << "\n";
  std::cout << "rss_measurement_method\tgetrusage.RUSAGE_SELF.ru_maxrss-kibibytes\n";
#endif
  std::cout << std::hexfloat << std::setprecision(17);
  std::cout << "internal_scaled_residual\t" << value.internal_scaled_residual << "\n";
  std::cout << "reverse_permutation_difference\t"
            << value.reverse_permutation_difference << "\n";
  std::cout << "cycle_permutation_difference\t"
            << value.cycle_permutation_difference << "\n";
  std::cout << "dense_orbit_spread\t" << value.dense_orbit_spread << "\n";
  std::cout << std::defaultfloat;
  std::cout << "dense_vector_fnv1a64\t" << std::hex << std::setw(16)
            << std::setfill('0') << value.dense_vector_fnv1a64 << std::dec
            << std::setfill(' ') << "\n";
  std::cout << "permutation_orientation_canary\t"
            << ((n < 3 || (permute_word(Count{1}, std::vector<int>{1, 2, 0}) == Count{4}))
                    ? "true"
                    : "false")
            << "\n";
  for (const auto& entry : value.counter.values) {
    std::cout << "counter\t" << entry.first << "\t" << entry.second << "\n";
  }
  std::cout << std::hexfloat << std::setprecision(17);
  for (std::size_t i = 0; i < order.size(); ++i) {
    const Occupation& a = order[i];
    std::cout << "coordinate\t" << i << "\t" << a.a0 << "\t" << a.a1 << "\t"
              << a.a2 << "\t" << a.a3 << "\t" << value.coefficients[i] << "\n";
  }
}

void print_timing(int n, int cycles, Count target_nanoseconds) {
  if (cycles < 30) {
    throw std::invalid_argument("timing protocol requires at least 30 cycles");
  }
  const std::vector<Occupation> order = occupation_order(n);
  const std::vector<std::string> algorithms = {"dense", "occupation", "rank", "closed"};
  std::map<std::string, Count> batches;
  for (const std::string& algorithm : algorithms) {
    const TimedEvaluator evaluator = resolve_timed_evaluator(algorithm);
    batches[algorithm] = calibrate_batch(evaluator, n, order, target_nanoseconds);
    for (int warmup = 0; warmup < 5; ++warmup) {
      measure_batch(evaluator, n, order, batches[algorithm]);
    }
  }

  std::cout << "protocol\trnt-star-cpp-timing-v1\n";
  std::cout << "n\t" << n << "\n";
  std::cout << "cycles\t" << cycles << "\n";
  std::cout << "target_nanoseconds\t" << target_nanoseconds << "\n";
  std::cout << "warmup_batches_per_algorithm\t5\n";
  std::cout << "compiler\t" << __VERSION__ << "\n";
  std::cout << "cplusplus\t" << __cplusplus << "\n";
  for (const std::string& algorithm : algorithms) {
    std::cout << "batch\t" << algorithm << "\t" << batches[algorithm] << "\n";
  }
  for (int cycle = 0; cycle < cycles; ++cycle) {
    for (int position = 0; position < static_cast<int>(algorithms.size()); ++position) {
      const std::string& algorithm = algorithms[
          static_cast<std::size_t>((cycle + position) % static_cast<int>(algorithms.size()))];
      const TimedEvaluator evaluator = resolve_timed_evaluator(algorithm);
      const BatchMeasurement measurement =
          measure_batch(evaluator, n, order, batches[algorithm]);
      std::cout << std::hexfloat << std::setprecision(17);
      std::cout << "sample\t" << cycle << "\t" << position << "\t" << algorithm << "\t"
                << batches[algorithm] << "\t" << measurement.nanoseconds << "\t"
                << measurement.checksum << "\n";
    }
  }
  std::cout << std::hexfloat << std::setprecision(17);
  std::cout << "sink\t" << timing_sink << "\n";
}

int parse_int(const char* value, const std::string& name) {
  const std::string text(value);
  std::size_t consumed = 0;
  const long parsed = std::stol(text, &consumed, 10);
  if (consumed != text.size() || parsed < 0 || parsed > 1000000000L) {
    throw std::invalid_argument("invalid " + name);
  }
  return static_cast<int>(parsed);
}

}  // namespace rnt_star

int main(int argc, char** argv) {
  try {
    if (argc == 4 && std::string(argv[1]) == "evaluate") {
      const int n = rnt_star::parse_int(argv[2], "n");
      rnt_star::print_evaluation(n, argv[3]);
      return 0;
    }
    if (argc == 5 && std::string(argv[1]) == "timing") {
      const int n = rnt_star::parse_int(argv[2], "n");
      const int cycles = rnt_star::parse_int(argv[3], "cycles");
      const int target_microseconds = rnt_star::parse_int(argv[4], "target microseconds");
      rnt_star::print_timing(
          n, cycles, static_cast<rnt_star::Count>(target_microseconds) * 1000);
      return 0;
    }
    std::cerr << "usage: star_benchmark evaluate N {dense|occupation|rank|closed}\n"
              << "       star_benchmark timing N CYCLES TARGET_MICROSECONDS\n";
    return 2;
  } catch (const std::exception& error) {
    std::cerr << "star_benchmark: " << error.what() << "\n";
    return 1;
  }
}
