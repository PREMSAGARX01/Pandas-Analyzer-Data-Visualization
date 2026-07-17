import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


class SalesDataAnalyzer:

    def __init__(self):
        self.data = None
        print("\nSales Data Analyzer Initialized.")

    def __del__(self):
        print("\nProgram Closed Successfully.")

    def load_data(self, file_path):
        try:
            self.data = pd.read_csv(file_path)
            print("\nDataset Loaded Successfully.")
            print(f"Rows : {self.data.shape[0]}")
            print(f"Columns : {self.data.shape[1]}")
        except FileNotFoundError:
            print("File not found.")
        except Exception as e:
            print("Error:", e)

    def explore_data(self):

        if self.data is None:
            print("Load dataset first.")
            return

        while True:

            print("\n========== EXPLORE DATA ==========")
            print("1. First 5 Rows")
            print("2. Last 5 Rows")
            print("3. Columns")
            print("4. Data Types")
            print("5. Dataset Information")
            print("6. Dataset Shape")
            print("7. Back")

            choice = input("Enter Choice : ")

            if choice == "1":
                print(self.data.head())

            elif choice == "2":
                print(self.data.tail())

            elif choice == "3":
                print(self.data.columns)

            elif choice == "4":
                print(self.data.dtypes)

            elif choice == "5":
                self.data.info()

            elif choice == "6":
                print(self.data.shape)

            elif choice == "7":
                break

            else:
                print("Invalid Choice.")

    def clean_data(self):

        if self.data is None:
            print("Load dataset first.")
            return

        while True:

            print("\n========== CLEAN DATA ==========")
            print("1. Check Missing Values")
            print("2. Remove Missing Values")
            print("3. Fill Missing Values")
            print("4. Remove Duplicate Rows")
            print("5. Back")

            choice = input("Enter Choice : ")

            if choice == "1":
                print(self.data.isnull().sum())

            elif choice == "2":
                self.data = self.data.dropna()
                print("Missing values removed.")

            elif choice == "3":
                self.data = self.data.fillna(0)
                print("Missing values filled.")

            elif choice == "4":
                self.data = self.data.drop_duplicates()
                print("Duplicate rows removed.")

            elif choice == "5":
                break

            else:
                print("Invalid Choice.")

    def mathematical_operations(self):

        if self.data is None:
            print("Load dataset first.")
            return

        sales = np.array(self.data["Sales"])
        profit = np.array(self.data["Profit"])

        while True:

            print("\n========== NUMPY OPERATIONS ==========")
            print("1. Total Sales")
            print("2. Total Profit")
            print("3. Maximum Sales")
            print("4. Minimum Sales")
            print("5. Average Sales")
            print("6. Square Root of Sales")
            print("7. Back")

            choice = input("Enter Choice : ")

            if choice == "1":
                print(np.sum(sales))

            elif choice == "2":
                print(np.sum(profit))

            elif choice == "3":
                print(np.max(sales))

            elif choice == "4":
                print(np.min(sales))

            elif choice == "5":
                print(np.mean(sales))

            elif choice == "6":
                print(np.sqrt(sales))

            elif choice == "7":
                break

            else:
                print("Invalid Choice.")
                
    def combine_data(self):

        if self.data is None:
            print("Load dataset first.")
            return

        extra = self.data.head(5)
        combined = pd.concat([self.data, extra], ignore_index=True)

        print("\nCombined DataFrame:")
        print(combined)

    def split_data(self):

        if self.data is None:
            print("Load dataset first.")
            return

        print("\nFirst Half:")
        print(self.data.iloc[:len(self.data)//2])

        print("\nSecond Half:")
        print(self.data.iloc[len(self.data)//2:])

    def search_sort_filter(self):

        if self.data is None:
            print("Load dataset first.")
            return

        while True:

            print("\n========== SEARCH / SORT / FILTER ==========")
            print("1. Search Product")
            print("2. Sort by Sales")
            print("3. Filter by Region")
            print("4. Back")

            choice = input("Enter Choice : ")

            if choice == "1":

                product = input("Enter Product Name : ")
                print(self.data[self.data["Product"].str.lower() == product.lower()])

            elif choice == "2":

                print(self.data.sort_values(by="Sales", ascending=False))

            elif choice == "3":

                region = input("Enter Region : ")
                print(self.data[self.data["Region"].str.lower() == region.lower()])

            elif choice == "4":
                break

            else:
                print("Invalid Choice.")

    def aggregate_functions(self):

        if self.data is None:
            print("Load dataset first.")
            return

        print("\nTotal Sales :", self.data["Sales"].sum())
        print("Average Sales :", self.data["Sales"].mean())
        print("Maximum Sales :", self.data["Sales"].max())
        print("Minimum Sales :", self.data["Sales"].min())
        print("Total Profit :", self.data["Profit"].sum())

    def statistical_analysis(self):

        if self.data is None:
            print("Load dataset first.")
            return

        print("\nStatistical Analysis")
        print(self.data.describe())

    def create_pivot_table(self):

        if self.data is None:
            print("Load dataset first.")
            return

        pivot = pd.pivot_table(
            self.data,
            values="Sales",
            index="Region",
            columns="Year",
            aggfunc="sum"
        )

        print("\nPivot Table")
        print(pivot)

    def visualize_data(self):

        if self.data is None:
            print("Load dataset first.")
            return

        while True:

            print("\n========== VISUALIZATION ==========")
            print("1. Bar Chart")
            print("2. Line Chart")
            print("3. Scatter Plot")
            print("4. Pie Chart")
            print("5. Histogram")
            print("6. Box Plot")
            print("7. Heatmap")
            print("8. Back")

            choice = input("Enter Choice : ")

            if choice == "1":

                self.data.groupby("Product")["Sales"].sum().plot(kind="bar")
                plt.title("Sales by Product")
                plt.show()

            elif choice == "2":

                plt.plot(self.data["Sales"])
                plt.title("Sales Line Chart")
                plt.show()

            elif choice == "3":

                plt.scatter(self.data["Sales"], self.data["Profit"])
                plt.xlabel("Sales")
                plt.ylabel("Profit")
                plt.title("Sales vs Profit")
                plt.show()

            elif choice == "4":

                self.data.groupby("Region")["Sales"].sum().plot(kind="pie", autopct="%1.1f%%")
                plt.ylabel("")
                plt.show()

            elif choice == "5":

                plt.hist(self.data["Sales"], bins=10)
                plt.title("Sales Histogram")
                plt.show()

            elif choice == "6":

                sns.boxplot(y=self.data["Sales"])
                plt.title("Box Plot")
                plt.show()

            elif choice == "7":

                sns.heatmap(self.data[["Sales", "Profit"]].corr(), annot=True, cmap="Blues")
                plt.title("Correlation Heatmap")
                plt.show()

            elif choice == "8":
                break

            else:
                print("Invalid Choice.")