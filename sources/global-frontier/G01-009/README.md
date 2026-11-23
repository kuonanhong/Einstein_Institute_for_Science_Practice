

# Global dominance of seasonality in shaping lake-surface-extent dynamics

  

## Overview

This repository contains the dataset for the manuscript "Global dominance of seasonality in shaping lake-surface-extent dynamics." (https://www.nature.com/articles/s41586-025-09046-3)

  

## Data Files

-  `monthly_lake_surface_extent.csv`: Raw data files containing time series of monthly lake surface extent and frozen flags

-  `monthly_lake_surface_extent_with_all_analysis.csv`: Complete dataset with all additional analyses

  

## Methodology

Please refer to the manuscript "Global dominance of seasonality in shaping lake-surface-extent dynamics." (https://www.nature.com/articles/s41586-025-09046-3)

  

## Usage

The two CSV files contain monthly lake surface extent time series for approximately 1.4 million lakes from LakeATLAS. Some lakes were removed due to merging and overlapping issues, as indicated by their GSW-based maximum extent during 1984–2021 (see manuscript for details). **When analyzing patterns of lake surface extent dynamics using this dataset, frozen periods should be masked using the provided flags (see manuscript for details).**

  

## Column Descriptions (`monthly_lake_surface_extent.csv`)

| Column Name | Unit/Type | Description |
|--|--|--|
| `Hylak_id`| integer| Unique identifier for each lake in the dataset, inherited from the LakeATLAS database.|
| `%Y-%m-%d`<br>(dates such as 2001-01-01, 276 columns total)| date| The date corresponding to monthly lake surface extent data. The data spans from 2001-01-01 to 2023-12-01 on a monthly basis.|
|`frozen_%Y-%m-%d`<br>(dates with 'frozen_' as prefix, 276 columns total)| bool| The frozen flag for each corresponding date. The data spans from 2001-01-01 to 2023-12-01 on a monthly basis. A lake is marked as frozen when the corresponding flag is True.|


## Column Descriptions (`monthly_lake_surface_extent_with_all_analysis.csv`)

| Column Name | Unit/Type | Description |
|--------|:----------------:|-----------------------------------------------------------------------------------|
| `Hylak_id`| integer| Unique identifier for each lake in the dataset, inherited from LakeATLAS.|
| `%Y-%m-%d`<br>(dates such as 2001-01-01, 276 columns total)| date| Monthly surface extent data, spanning from 2001-01-01 to 2023-12-01.|
|`frozen_%Y-%m-%d`<br>(dates with 'frozen_' as prefix, 276 columns total)| bool| Frozen status flags for each month from 2001-01-01 to 2023-12-01. True indicates the lake is frozen.|
|`high_water_extreme_%Y-%m-%d`<br>(dates with 'high_water_extreme_' as prefix, 276 columns total)| bool| The seasonality-induced high-water extreme flag for each corresponding month, spanning from 2001-01-01 to 2023-12-01 on a monthly basis. A value of True indicates that the lake experienced a seasonality-induced high-water extreme during that month (see manuscript for details).|
|`increases_in_high_water_extremes_frequency`| float (0–1)| The change in frequency of seasonality-induced high-water extremes between 2001–2011 and 2013–2023. Calculated as _`n_extreme_second_period / n_obs_second_period - n_extreme_first_period / n_obs_first_period`_ (these four columns are calculated during runtime). A positive value indicates an increase in high-water extreme frequency, while a negative value indicates a decrease (see manuscript for details).|
|`increases_in_high_water_extremes_p`| float (0–1)| The p-value for testing changes in seasonality-induced high-water extreme frequencies between 2001–2011 and 2013–2023, calculated using a proportions z-test.|
|`increases_in_high_water_extremes_count`| integer| The change in the number of seasonality-induced high-water extremes between 2001–2011 and 2013–2023, calculated as _`n_extreme_second_period - n_extreme_first_period`_ (calculated during runtime). A positive value indicates an increase in seasonality-induced high-water extremes, while a negative value indicates a decrease.|
|`max_deviations_of_high_water_extremes`<br>`_from_annual_means_second_period`| float (km²)| The maximum deviation (positive values) of seasonality-induced high-water extremes from annual means during 2013–2023. Since seasonality-induced high-water extremes cause lake surface expansion, these deviations are positive. The maximum value represents the largest expansion effect (see manuscript for details).
|`percentage_of_extreme_high_water_compared`<br>`_with_long_term_trends_plus_average_seasonality`| percentage (%)| The relative effect of seasonality-induced high-water extremes compared to its sum with the combined effects of long-term trends and average seasonality during 2013–2023. Calculated as `max_deviations_of_high_water_extremes_from_annual_means_second_period` / (`max_deviations_of_high_water_extremes_from_annual_means_second_period` + 23*abs(`linear_trend_of_stl_trend_per_period`) + `mean_seasonal_amplitude`).
|`low_water_extreme_%Y-%m-%d`<br>(dates with 'low_water_extreme_' as prefix)| bool| The seasonality-induced low-water extreme flag for each corresponding date, spanning from 2001-01-01 to 2023-12-01 on a monthly basis (276 columns total). A value of True indicates that the lake experienced a seasonality-induced low-water extreme during that month.|
|`increases_in_low_water_extremes_frequency`| float (0–1)| The change in frequency of seasonality-induced low-water extremes between 2001–2011 and 2013–2023. Calculated as _`n_extreme_second_period / n_obs_second_period - n_extreme_first_period / n_obs_first_period`_ (these four columns are calculated during runtime). A positive value indicates an increase in low-water extreme frequency, while a negative value indicates a decrease.|
|`increases_in_low_water_extremes_p`| float (0–1)| The p-value for testing changes in seasonality-induced low-water extreme frequencies between 2001–2011 and 2013–2023, calculated using a proportions z-test.|
|`increases_in_low_water_extremes_count`| integer| The change in the number of seasonality-induced low-water extremes between 2001–2011 and 2013–2023. Calculated as _`n_second_period_extreme - n_first_period_extreme`_ (calculated during runtime). A positive value indicates an increase in low-water extremes, while a negative value indicates a decrease.|
|`min_deviations_of_low_water_extremes`<br>`_from_annual_means_second_period`| float (km²)| The minimum deviation (negative value) of seasonality-induced low-water extremes from annual means during 2013–2023. Since seasonality-induced low-water extremes cause lake surface shrinkage, these deviations are negative. The minimum value represents the maximum shrinking effect.
|`percentage_of_extreme_low_water_compared`<br>`_with_long_term_trends_plus_average_seasonality`| percentage (%)| The relative effect of seasonality-induced low-water extremes compared to its sum with the combined effects of long-term trends and average seasonality during 2013–2023. Calculated as `min_deviations_of_low_water_extremes_from_annual_means_second_period` / (abs(`min_deviations_of_low_water_extremes_from_annual_means_second_period`) + 23*abs(`linear_trend_of_stl_trend_per_period`) + `mean_seasonal_amplitude`).
|`ppd_pk_sav`| people per km²| Population density (people per km²) of the BasinATLAS level-06 basin containing the lake (see details in [BasinATLAS Catalog](https://data.hydrosheds.org/file/technical-documentation/BasinATLAS_Catalog_v10.pdf)).|
|`Lake_name`| string| The lake's name as documented in the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf).|
|`Country`| string| The country where the lake is located (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).|
|`Continent`| string| The continent where the lake is located (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).|
|`Poly_src`| string| The source of the lake polygon data (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).|
|`Lake_type`| integer| Indicator for lake type (1: lake, 2: reservoir, 3 natural lake with regulation structure) (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).|
|`Grand_id`| integer| The ID of the corresponding reservoir in the GRanD database, or 0 if there is no corresponding GRanD record (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).|
|`Lake_area`| float (km²)| Lake surface area as documented in HydroLAKES (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).|
|`Shore_len`| float (km)| Shoreline length as documented in HydroLAKES (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).|
|`Shore_dev`| float| Shoreline development index, calculated as the ratio of shoreline length to the circumference of a circle with equal area (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).|
|`Vol_total`| float (million m³)| Total volume of the lake (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).|
|`Vol_res`| float (million m³)| Reported reservoir volume (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).
|`Vol_src`| integer (1, 2, or 3)| Source of the volumn data (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).
|`Depth_avg`| float (m)| Average depth of the lake (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).
|`Dis_avg`| float (m³/s)| Average long-term discharge flowing through the lake (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).
|`Res_time`| float (days)| Average residence time of the lake water (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).
|`Elevation`| float (m)| Elevation of lake surface (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).
|`Slope_100`| float (degrees)| Average slope within a 100 meter buffer around the lake polygon (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).
|`Whsd_area`| float (km²)| Area of the watershed associated with the lake (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).
|`Pour_long`| float (degrees)| Longitude of the pour point (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).
|`Pour_lat`| float (degrees)| Latitude of the pour point (see the [HydroLAKES technical documentation](https://data.hydrosheds.org/file/technical-documentation/HydroLAKES_TechDoc_v10.pdf)).
|`geometry`| geometry polygon| The geometry of the buffered lake polygon (originating from LakeATLAS and updated using GLAKES) (see manuscript for details).|
|`centroid`| geometry point| The geometric center (centroid) of the lake polygon.|
|`mean_area`| float (km²)| The mean lake surface extent during the period 2001–2023.|
|`mean_seasonal_amplitude`| float (km²)| The mean seasonality (measured as intra-annual standard deviation) of lake surface extent during 2001–2023.|
|`linear_trend_of_standard_deviation_per_period`| float (km²/year)| The linear trend in the seasonality (measured as intra-annual standard deviation) of lake surface extent during 2001–2023.|
|`linear_trend_of_standard_deviation_percentage_per_period`| percentage (%/year)| The linear trend in seasonality (measured as intra-annual standard deviation) expressed as a percentage of average seasonality during 2001–2023.|
|`linear_trend_of_stl_trend_per_period`| float (km²/year)| The linear trend in lake surface extent derived from the STL trend component during 2001–2023.|
|`linear_trend_of_stl_trend_percentage_per_period`| percentage (%/year)| The linear trend in lake surface extent (derived from STL trend component) expressed as a percentage of the average of trend terms during 2001–2023.|
|`rao_mk_test_on_stl_trend_p`| float (0–1)| The p-value from the Rao-Kendall test applied to the STL trend components during 2001–2023.|
|`rao_mk_test_on_seasonal_amplitude_p`| float (0–1)| The p-value from the Rao-Kendall test applied to seasonality (measured as intra-annual standard deviation) during 2001–2023.|
|`ari_ix_uav`| index value| The global aridity index value for the lake (see [LakeATLAS Catalog](https://data.hydrosheds.org/file/technical-documentation/LakeATLAS_Catalog_v10.pdf)).|
|`climate_zone`| string (humid or arid)| The climate zone classification of the lake based on the aridity index (ari_ix_uav), using a threshold value of 0.65.|
|`EXTENT`| string| The permafrost extent at the lake's location (see [Circum-Arctic Map of Permafrost and Ground-Ice Conditions, Version 2](https://nsidc.org/data/ggd318/versions/2))|
|`annual_means_std`| float (km²)| The standard deviation of annual mean lake surface extent during 2001–2023, representing the non-seasonal component of lake surface extent dynamics.|
|`seasonality_dominance_percentage`| percentage (%)| The relative contribution of seasonality to lake surface extent dynamics during 2001–2023, calculated as `mean_seasonal_amplitude` / (`mean_seasonal_amplitude` + `annual_means_std`).
|`gsw_missing_%Y-%m-%d`| float (m²)| The area of non-valid pixels in the GSW dataset (primarily due to cloud contamination and Landsat 7 sensor failure) within the buffered boundary of each lake. This represents missing data in the GSW dataset.|
|`my_missing_%Y-%m-%d`| float (m²)| The area of non-valid pixels (due to cloud contamination) for the corresponding lake, representing missing data in this study (see manuscript for details).|
|`lake_boundary_area`| float (m²)| The area of the buffered lake boundary for the corresponding lake.|
|`lake_boundary_area_unbuffered`| float (km²)| The area of the lake's boundary without any buffer zone applied.|
|`mean_total_variation`| float (km²)| The mean total variation in lake surface extent during 2001–2023, calculated as the sum of `mean_seasonal_amplitude` and `annual_means_std`.|
|`total_variation_relative_to_total_area`| percentage (%)| The ratio of total variation to the lake's total area, calculated as `mean_total_variation` / `lake_boundary_area_unbuffered`.|