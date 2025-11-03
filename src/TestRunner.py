import csv
import matplotlib.pyplot as plt
import numpy as np
import question1 as q1
import question2 as q2
import question3 as q3
import question4 as q4


def testrunner():

    list_population = []

    """Storing population dictionary data inside list"""

    with open("data/country_pop.csv") as csvfile:
        populationdict = csv.DictReader(csvfile)
        for population in populationdict:
            list_population.append(population)

    q1.question1_population_india_years(list_population)
    q2.question_2_Population_ASEAN(list_population)
    q3.question3_SAARC_year(list_population)
    q4.question4_ASEAN_2004_2014(list_population)
