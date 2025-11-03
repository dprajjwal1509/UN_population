import matplotlib.pyplot as plt


# Question 2 : For the year 2014. Bar Chart of population of ASEAN countries


def question_2_Population_ASEAN(list_population):
    population_ASEAN = {}
    ASEAN = [
        "Brunei Darussalam",
        "Cambodia",
        "Indonesia",
        "Lao PDR",
        "Malaysia",
        "Myanmar",
        "Philippines",
        "Singapore",
        "Thailand",
        "Vietnam",
    ]

    for data in list_population:
        year = data["year"]
        country = data["country"]

        if year == "2014" and country in ASEAN:
            if country not in population_ASEAN:
                population_ASEAN[country] = 0
            population_ASEAN[country] += int(data["population"])

    # calling plot function
    question2_plot(population_ASEAN)


# Plot function


def question2_plot(population_ASEAN):
    # Plotting Using Bar Graph

    country = list(population_ASEAN.keys())
    population = list(population_ASEAN.values())

    plt.figure(figsize=(10, 6))
    plt.bar(country, population)
    plt.title("Population of ASEAN countries")
    plt.xlabel("Country")
    plt.ylabel("Population (in Thousand)")
    plt.xticks(rotation=45)
    plt.savefig("outputs/question_2.png")
    plt.show()
