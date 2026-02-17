from optimizer import optimize, simulate_with_worklog, export_worklog_csv


def main():
    print()
    print("=" * 60)
    print("  GENETIC OPTIMIZATION: MINIMIZE TIME")
    print("=" * 60)
    best_time_strategy, best_time_result = optimize(
        objective="time",
        population_size=1000,
        generations=200,
        mutation_rate=0.20
    )
    
    print()
    print("=" * 60)
    print("  GENETIC OPTIMIZATION: MINIMIZE COST")
    print("=" * 60)
    best_cost_strategy, best_cost_result = optimize(
        objective="cost",
        population_size=1000,
        generations=200,
        mutation_rate=0.20,
    )
    
    print()
    print("=" * 60)
    print("  GENETIC OPTIMIZATION: NO SPECIALISTS (MINIMIZE TIME)")
    print("=" * 60)
    ns_time_strategy, ns_time_result = optimize(
        objective="time",
        population_size=1000,
        generations=200,
        mutation_rate=0.20,
        config="no_specialists",
    )

    print()
    print("=" * 60)
    print("  GENETIC OPTIMIZATION: NO SPECIALISTS (MINIMIZE COST)")
    print("=" * 60)
    ns_cost_strategy, ns_cost_result = optimize(
        objective="cost",
        population_size=1000,
        generations=200,
        mutation_rate=0.20,
        config="no_specialists",
    )

    print()
    print("=" * 60)
    print("  SUMMARY")
    print("=" * 60)
    print(f"  Least Time (specialists):     {best_time_result}")
    print(f"  Least Cost (specialists):     {best_cost_result}")
    print(f"  Least Time (no specialists):  {ns_time_result}")
    print(f"  Least Cost (no specialists):  {ns_cost_result}")

    print()
    print("  Exporting worklogs...")
    _, time_worklog = simulate_with_worklog(best_time_strategy)
    export_worklog_csv(time_worklog, "worklog_least_time.csv")

    _, cost_worklog = simulate_with_worklog(best_cost_strategy)
    export_worklog_csv(cost_worklog, "worklog_least_cost.csv")

    _, ns_time_worklog = simulate_with_worklog(ns_time_strategy, config="no_specialists")
    export_worklog_csv(ns_time_worklog, "worklog_no_specialists_least_time.csv")

    _, ns_cost_worklog = simulate_with_worklog(ns_cost_strategy, config="no_specialists")
    export_worklog_csv(ns_cost_worklog, "worklog_no_specialists_least_cost.csv")


if __name__ == "__main__":
    main()
