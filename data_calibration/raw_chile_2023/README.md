# Chile 3-sector calibration: raw source (found 2026-11-27)

- `cou_12x12_ref2023.xlsx`: Banco Central de Chile, Cuadros de Oferta y Utilizacion 12x12, 2018 base,
  reference year 2023 (billions of 2023 pesos). Sheet order: Cuadro 1..25 = worksheet 3..27.
- `mip_12x12_ref2023.xlsx`: the matching 12x12 input-output matrix file.
- `aggregate_chile_2023.pl <unzipped xlsx dir>`: aggregates to Resource {1,2} / Manufacturing {3,4,5} /
  Services {6..12} at basic prices (Cuadros 19, 20, 21, 22, 23) and prints the model primitives.
  Usage: `unzip cou_12x12_ref2023.xlsx -d /tmp/cou && perl aggregate_chile_2023.pl /tmp/cou`.

It reproduces EXACTLY (4 decimals) the primitives hard-coded in `open_economy_network_chile*.mod`
(Omega^H, Omega^F, alpha, beta^H, export shares), so this is the source of the 3-sector calibration.
It also gives the imported share of household consumption: 33,346 / 149,102 = 0.2236 (imported HH
consumption incl. residents' direct purchases abroad, product row 13, over total HH consumption, basic prices);
0.207 excluding row 13; 0.233 at purchasers' prices. The model uses BF_TOT = 0.2236 since 2026-11-27 (was an
assumed 0.10).

These files are copies of `data_calibration/cou_12x12.xlsx` / `mip_12x12.xlsx` on the machine where they were
downloaded (15 July 2026). On another machine those names held the 2008-base table used by the full-resolution
run and `code/chile2008_point.m`; this folder keeps the 2023 vintage under unambiguous names.
