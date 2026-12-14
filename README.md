# final_project
Final project for programming basics course 

## About data
The data comes from MEGA14C, a published database of radiocarbon dates
from Ice Age mammal bones in Eurasia and North America
(Herrando-Pérez et al., *Scientific Data*, 2026,
https://doi.org/10.1038/s41597-026-06562-3).

One row is one radiocarbon date of one bone or tooth sample.

For this project I kept only mammoths. 

Also I kept only the columns that would need for data analysis. Here is a list of them and what each of them means:

Genus_Species           = Just species name,
Date                    = Radiocarbon age in years BP,
δ13C                    =  Carbon stable isotope ratio in bone collagen. Shows what kind of plants were at the base of the animal's 
                        diet and what its habitat was like. 
δ15N                    = Nitrogen stable isotope ratio in bone collagen. Grows with each step up the food chain, so it shows 
                        the animal's trophic level. It is also higher in dry environments.
Geolocation             = Broad area where the bone was found