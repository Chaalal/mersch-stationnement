from urllib.request import urlretrieve

# Données de data.public.lu (licence CC0), sauf les relevés P+R, collectés par nous via l'API open data des CFL
VEHICULES = "https://download.data.public.lu/resources/types-de-vehicules-par-localite/"
POPULATION = "https://download.data.public.lu/resources/"

fichiers = {
    # Occupation des P+R CFL, relevée toutes les 10 min depuis le 1er décembre 2026 (projet odm-mersch-parking)
    "pr_occupation.csv": "https://raw.githubusercontent.com/Chaalal/odm-mersch-parking/main/data/raw/pr_cfl/occupancy.csv",
    # Utilisation du sol pour les transports, relevé 2022 (MMTP) : 327 Mo, pas mis sur GitHub (trop lourd)
    "utilisation_sol_transports_2022.gpkg": "https://download.data.public.lu/resources/utilisation-du-sol-pour-les-transports-2022/20260715-070812/utilisation-du-sol-pour-les-transports-2022.gpkg",
    # Véhicules par localité (SNCA)
    "vehicules_2017-08.xlsx": VEHICULES + "20170817-152217/Parc_automobile_par_localite_201708.xlsx",
    "vehicules_2018-02.xlsx": VEHICULES + "20180222-121239/Parc_automobile_par_localite_201802.xlsx",
    "vehicules_2019-02.xlsx": VEHICULES + "20190416-104204/parc-automobile-par-localite-201902.xlsx",
    "vehicules_2020-10.xlsx": VEHICULES + "20201008-150045/parc-automobile-par-localite-202010.xlsx",
    "vehicules_2022-01.xlsx": VEHICULES + "20220112-111419/parc-automobile-par-localite-202201.xlsx",
    "vehicules_2023-06.xlsx": VEHICULES + "20230629-161935/parc-automobile-par-localite-202306.xlsx",
    # Population par localité (RNPP)
    "population_2019-12.csv": POPULATION + "population-par-localite-population-per-locality/20200103-193534/rnrpp-population-commune-localite.csv",
    "population_2020-09.csv": POPULATION + "population-par-localite-population-per-locality/20201005-075227/rnrpp-population-commune-localite.csv",
    "population_2021-12.csv": POPULATION + "population-par-localite-population-per-locality/20220101-161944/rnrpp-population-commune-localite.csv",
    "population_2023-06.csv": POPULATION + "registre-national-des-personnes-physiques-rnpp-population-par-localite-population-per-locality/20230701-212202/rnrpp-population-commune-localite.csv",
    "population_2026-09.csv": POPULATION + "registre-national-des-personnes-physiques-rnpp-population-par-localite-population-per-locality/20261002-141936/rnrpp-population-commune-localite.csv",
}

for nom, url in fichiers.items():
    urlretrieve(url, "data/raw/" + nom)
    print("téléchargé :", nom)
