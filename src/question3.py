import matplotlib.pyplot as plt

# Question 3 : Total SAARC population vs. year.


def question3_SAARC_year(list_population):

    SAARC_Population = {}
    SAARC = [
        "Afghanistan",
        "Pakistan",
        "India",
        "Bangladesh",
        "Bhutan",
        "Maldives",
        "Nepal",
        "Sri Lanka",
    ]

    for data in list_population:
        year = data["year"]
        country = data["country"]

        if country in SAARC:
            if year not in SAARC_Population:
                SAARC_Population[year] = 0
            SAARC_Population[year] += int(data["population"])

    # Calling Plot Function
    question3_plot(SAARC_Population)


# Plot Function
def question3_plot(SAARC_Population):
    # Plotting Using Bar Graph

    year = list(SAARC_Population.keys())
    population = list(SAARC_Population.values())

    plt.figure(figsize=(25, 6))
    plt.bar(year, population)
    plt.title("Population of SAARC countries")
    plt.xlabel("Year")
    plt.ylabel("Population (in Thousand)")
    plt.xticks(rotation=45)
    plt.savefig("outputs/question_3.png")
    plt.show()
