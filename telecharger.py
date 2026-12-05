from urllib.request import urlretrieve

# Population par localité au 30/06/2023 (RNPP, data.public.lu, CC0)
urlretrieve(
    "https://download.data.public.lu/resources/registre-national-des-personnes-physiques-rnpp-population-par-localite-population-per-locality/20230701-212202/rnrpp-population-commune-localite.csv",
    "data/raw/population_2023-06.csv",
)

# Véhicules par localité en juin 2023 (SNCA, data.public.lu, CC0)
urlretrieve(
    "https://download.data.public.lu/resources/types-de-vehicules-par-localite/20230629-161935/parc-automobile-par-localite-202306.xlsx",
    "data/raw/vehicules_2023-06.xlsx",
)
