import matplotlib.pyplot as plt
import numpy as np


# Question 4 :Grouped Bar Chart - ASEAN population vs. years


def question4_ASEAN_2004_2014(list_population):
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
    list_ASEAN_2004_2014 = {}
    min_year = 2004
    max_year = 2014

    for data in list_population:
        year = int(data["year"])
        country = data["country"]

        if min_year <= year <= max_year and country in ASEAN:
            if year not in list_ASEAN_2004_2014:
                list_ASEAN_2004_2014[year] = {}
            if country not in list_ASEAN_2004_2014[year]:
                list_ASEAN_2004_2014[year][country] = 0

            list_ASEAN_2004_2014[year][country] += int(data["population"])

    # Calling plot function

    question4_plot(list_ASEAN_2004_2014, ASEAN)


# Plot Function


def question4_plot(list_ASEAN_2004_2014, ASEAN):

    years = sorted(list(list_ASEAN_2004_2014.keys()))
    data = []

    # build the list of lists
    for country in ASEAN:
        count = []
        for year in years:
            count.append(list_ASEAN_2004_2014[year].get(country, 0))
        data.append(count)

    # positions for each year
    x = np.arange(len(years))
    bar_width = 0.08  # width of each bar
    y = list(range(len(years)))

    plt.figure(figsize=(14, 6))

    y = list(range(len(years)))  # plain list

    for i, country in enumerate(ASEAN):
        shifted_x = [val + i * bar_width for val in y]  # shift each element manually
        plt.bar(shifted_x, data[i], width=bar_width, label=country)

    plt.xticks([val + bar_width * len(ASEAN) / 2 for val in y], years)

    plt.xlabel("Year")
    plt.ylabel("Population (thousands)")
    plt.title("Population of ASEAN Countries (2004–2014)")
    plt.tight_layout()
    plt.legend()
    plt.savefig("outputs/question_4.png")
    plt.show()
