from sales_data_analyzer import SalesDataAnalyzer


def main():

    analyzer = SalesDataAnalyzer()

    file_name = input("Enter CSV file name: ")
    analyzer.load_data(file_name)

    while True:

        print("\n========== SALES DATA ANALYZER ==========")
        print("1. Explore Data")
        print("2. Clean Data")
        print("3. Mathematical Operations")
        print("4. Combine Data")
        print("5. Split Data")
        print("6. Search / Sort / Filter")
        print("7. Aggregate Functions")
        print("8. Statistical Analysis")
        print("9. Pivot Table")
        print("10. Visualization")
        print("11. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            analyzer.explore_data()

        elif choice == "2":
            analyzer.clean_data()

        elif choice == "3":
            analyzer.mathematical_operations()

        elif choice == "4":
            analyzer.combine_data()

        elif choice == "5":
            analyzer.split_data()

        elif choice == "6":
            analyzer.search_sort_filter()

        elif choice == "7":
            analyzer.aggregate_functions()

        elif choice == "8":
            analyzer.statistical_analysis()

        elif choice == "9":
            analyzer.create_pivot_table()

        elif choice == "10":
            analyzer.visualize_data()

        elif choice == "11":
            print("\nThank you for using Sales Data Analyzer.")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()