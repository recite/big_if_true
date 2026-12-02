# County rollouts and the 2020 election

## How large was the gain before 2020?

### Takeaway

Washington and the multistate analyses give low-single-digit increases in general-election turnout. They partly reuse the same policy changes and election returns. [Washington study](https://doi.org/10.1017/psrm.2013.5) · [Barber and Holbein](https://doi.org/10.1126/sciadv.abc7685) · [Thompson et al. data construction](https://github.com/stanford-dpl/vbm/blob/master/code/prep_participation_tables.do)

### Cited Findings

- Gerber, Huber and Hill (2013), Table 3, columns 1 and 3. In Washington's 39 counties, 1996–2010, moving to an all-mail election increased turnout per 100 registered voters by 2.6 points in presidential elections (county-clustered SE 0.7) and 3.3 in midterms (SE 1.4). There are 156 county-election observations in each model. People who had already opted into permanent absentee voting continued receiving their ballot. The countywide estimate includes them. [Published paper, p. 98](https://www.eac.gov/sites/default/files/document_library/files/Identifying.the_.effect.of_.all_.mail_.elections.on_.turnout.pdf#page=9)
- Barber and Holbein (2020), Figure 2, models 1–2. The estimate was 2.9 points per 100 voting-age citizens (Census denominator available 2004–2018, p < 0.001), and 1.8 points per 100 residents including children and noncitizens (1992–2018, p < 0.001). The original specifications use county and state-by-year indicators and county-specific linear trends. A simpler specification predicted turnout differences before the reform. The individual voter files from Utah and Washington constitute a separate analysis. [Published paper, pp. 2–5](https://static1.squarespace.com/static/51841c73e4b04fc5ce6e8f15/t/5f47dba630d1ff7249529543/1598544807565/Science_Final.pdf)
- Thompson et al. (2020), Table 3, columns 2 and 5. The turnout model estimates 2.2 points (SE 0.7) per 100 voting-age citizens in 126 counties across California, Washington and Utah. The mail-share model estimates 15.7 points (SE 3.5) as a fraction of ballots cast, across 58 California counties. The authors' Stata do-file explicitly limits columns 4–6 to California. Their data preparation code identifies the Gerber et al. files as the source for Washington. [Published paper](https://doi.org/10.1073/pnas.2007249117) · [Table 3 code](https://github.com/stanford-dpl/vbm/blob/master/code/make_participation_table.do) · [Data source](https://github.com/stanford-dpl/vbm/blob/master/code/prep_participation_tables.do)

### Inferences

- The distinction between a ballot arriving at home and a voter deciding to participate helps interpret the large difference between mode and participation. The different state coverage and denominators preclude computing a fraction of voters newly mobilized by dividing 2.2 by 15.7.

### Gaps

- These administrative reforms rolled out through policy decisions. Simultaneous changes in a county that depart from its prior trend remain possible. [Barber and Holbein, Methods](https://doi.org/10.1126/sciadv.abc7685)

## Did the same policy look different during the pandemic?

### Takeaway

Two studies of the 2020 election found a greater increase in counties that began mailing ballots automatically to voters. Their units, windows and comparison groups differ. [Amlani and Collitt](https://doi.org/10.1089/elj.2021.0015) · [McGhee et al.](https://doi.org/10.1177/20531680221089197)

### Cited Findings

- Amlani and Collitt (2022), Table 2, column 4. Relative to counties with unchanged policies, the estimated increase between 2016 and 2020 was 2.568 points of the voting-age population (SE 0.845, clustered by state) in counties that switched from no-excuse applications to sending ballots automatically. Their county classification counts 169 switching counties and 1,473 unchanged counties. The latter include counties with different prior policies. The regression also includes other policy-change groups. The two-period design gives no direct check for divergent trends before 2016. [Published article, Tables 1–2](https://doi.org/10.1089/elj.2021.0015)
- McGhee, Paluch and Romero (2022), Figure 3. County-level analysis covering 1992–2020 presidential elections estimates approximately four additional voters per 100 registered voters before 2020 and 5.6 in 2020 for universal mailed ballots. Table 1 reports 3.6 points (SE 0.8) in 2020 when matching counties and 4.4 (SE 2.3) when adjusting for past turnout. The authors find a slight upward trend in adopting counties before the policy. Restricting their panel to 2008–2020 yields a pre-2020 effect of 0.8 points and the same 5.6-point estimate for 2020, per note 7. [Article, Figures 1 and 3, Table 1, note 7](https://journals.sagepub.com/doi/10.1177/20531680221089197)

### Inferences

- These estimates establish a useful comparison for real-world turnout in a high-interest election. The overlapping 2020 counties make an average across the papers a misleading summary of independent policy episodes.

### Gaps

- The turnout totals alone cannot separate voters returning who had voted in previous elections, new participants, and people who would otherwise have missed just this particular election. [McGhee et al., data section](https://journals.sagepub.com/doi/10.1177/20531680221089197)

## Can a change in how people vote be distinguished from a change in who turns out?

### Takeaway

Yoder et al. (2021) measured both in a single group in Texas. Registered voters could request a ballot without providing an excuse once they turned 65. The much larger change was in their choice of voting method. [Published paper, Table 1](https://dthompson.scholar.ss.ucla.edu/wp-content/uploads/sites/19/2022/01/Yoder_et_al_Science_Advances_2021.pdf#page=4)

### Cited Findings

- In Texas in 2020, voting absentee was 9.50 percentage points higher at age 65 than at age 64 (robust SE 0.06). Voting early in person fell 8.81 points, voting on election day in person fell 0.67 points, and turnout by any method rose 0.02 points (SE 0.12). All four estimates use the applicable voter-file population as denominator. In Indiana, the corresponding change in absentee voting was 5.34 points (SE 0.17) and total turnout rose 0.25 points (SE 0.22). [Article, Table 1](https://dthompson.scholar.ss.ucla.edu/wp-content/uploads/sites/19/2022/01/Yoder_et_al_Science_Advances_2021.pdf#page=4)

### Inferences

- The Texas numbers give an unusually direct example of substitution because the denominators and sample agree. The policy removes the excuse requirement while retaining the application requirement. It is an adjacent benchmark for the change in voting method and should be labeled separately from automatic delivery.

### Gaps

- Eligibility changes at age 65, and turnout can change with age for other reasons. The estimates are local to voters near this threshold, especially during an election held in a pandemic. [Article, Results](https://doi.org/10.1126/sciadv.abk1755)
