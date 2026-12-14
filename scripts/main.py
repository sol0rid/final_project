import os
import matplotlib.pyplot as plt
import pandas as pd
from questions import ( q1_age_summary,
                       q2_top3_and_bottom3_by_age,
                       q3_dN15_mean_for_selected_species,
                       q4_how_many_is_older,
                       q5_corr_age_vs_diet,
                       q6_corr_geo_vs_diet,
                       q7_last_survivors)
from plots import ( plot_age_histogram,
                   plot_age_vs_diet,
                   plot_latitude_vs_diet,
                   plot_youngest_by_region)
from load_data import load_data
from explore import explore

m = load_data()

explore(m)

q1_age_summary(m)
q2_top3_and_bottom3_by_age(m)
q3_dN15_mean_for_selected_species(m)
q4_how_many_is_older(m)
q5_corr_age_vs_diet(m)
q6_corr_geo_vs_diet(m)
q7_last_survivors(m)

plot_age_histogram(m)
plot_age_vs_diet(m)
plot_latitude_vs_diet(m)
plot_youngest_by_region(m)