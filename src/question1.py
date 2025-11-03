import matplotlib.pyplot as plt


# Question 1 : Population of India vs Years
def question1_population_india_years(list_population):
    total_population_india_year = {}

    for data in list_population:
        country = data["country"]
        year = data["year"]

        if country.lower() == "india":
            if year not in total_population_india_year:
                total_population_india_year[year] = 0

            total_population_india_year[year] = float(data["population"])

    # Calling Plot Function
    question1_plot(total_population_india_year)


# Plot Function
def question1_plot(total_population_india_year):

    # Plotting bar graph
    plt.figure(figsize=(25, 5))
    plt.bar(total_population_india_year.keys(), total_population_india_year.values())
    plt.xlabel("Year")
    plt.ylabel("Population (In thousands)")
    plt.xticks(rotation=45)
    plt.savefig("outputs/question_1.png")
    plt.show()
