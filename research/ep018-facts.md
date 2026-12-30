# Ep. 018 — ATM jackpotting: fact sheet

Information date: 30 December 2026. Nothing here is a conviction unless it says so.

## Editorial rules for this episode
- No defendant is named. People charged are "charged" / "accused" / "prosecutors allege". The DOJ links the Nebraska cases to a gang it designates as a terrorist organisation; we say "a Venezuelan gang the US government has designated a terrorist organisation" once, attributed to the Justice Department, and nothing about immigration or politics.
- No technical how-to: no file names, no tools, no step order an attacker could follow. Only what investigators publicly describe at a high level (physical access, malware, the software layer that controls the cash dispenser).
- No bank, credit union or ATM-maker logos or names on screen except where a public source names them in a historical fact (we don't need any; keep generic).
- Faces: none. Illustrations only.

## Sources

**S1 — FBI FLASH-20260219-001, 19 Feb 2026** ("Increase in Malware Enabled ATM Jackpotting Incidents Across United States"; copy at dob.texas.gov; also ic3.gov/CSA/2026/260219.pdf).
- 1,900 jackpotting incidents reported since 2020; over 700 of them in 2025, with more than $20 million in losses.
- Attackers get physical access, install malware such as the Ploutus family, and take control of the layer that tells the machine to dispense cash; no card or customer account needed.
- Cash can come out in minutes; often not noticed until after.
- Targets Windows-based ATMs; works across manufacturers with little change.
- Defences recommended: vibration/temperature sensors, locks not sold online, alarms on the service door, barriers around the cash box, cameras that keep footage; disk encryption, boot integrity checks, hardware allowlisting, automatic shutdown on attack indicators; logging and alerts for unplanned door openings and cash problems; staff training.

**S2 — WISN 12 / CNN, syndicated 15 Nov 2026** ("FBI warns of growing bank robbery trend where thieves install malware on ATMs").
- Glendale, Wisconsin, March 2026: video shows two men pull up to a bank ATM; instead of a PIN, one uses a key to get inside the machine; the screen goes black and appears to reboot; they drive away.
- About an hour later they return and pull out stack after stack of money, fanning the bills, showing it off for a selfie.
- Glendale: roughly $110,000. A week later, Greenfield: roughly $230,000 from a bank's ATM. Unclear if connected.
- FBI calls it a new way to rob a bank.

**S3 — US Department of Justice, Office of Public Affairs, 20 Feb 2026** ("Six More Defendants Charged in International 'ATM Jackpotting' Scheme").
- Indictment in the District of Nebraska; six more defendants, 93 charged in total.
- Losses to victim financial institutions over $6 million, at least $1.74 million more attempted.
- Losses above $100,000 per jackpotting attempt (as alleged).
- Charges: conspiracy to commit bank fraud; conspiracy to commit bank burglary and computer fraud; bank fraud; bank burglary; damage to computers. Maximum 20–335 years.
- DOJ ties the case to Tren de Aragua, a designated Foreign Terrorist Organization; earlier indictments Oct 2025, Dec 2025, Jan 2026.

**S4 — DOJ, 26 Jan 2026** (87 defendants after 31 more; Nebraska; Ploutus named in court documents; groups travelled with several vehicles, surveyed banks and credit unions, noted security features). Also DOJ Dec 2025 (54 charged; Ploutus variant) as reported by SecurityWeek / The Register, 19 Dec 2025; total jackpotting losses ~$40.7 million since 2021 per DOJ (as reported by Security Affairs, 20 Feb 2026).

**S5 — Wired, July 2010; Computerworld / CSO, July 2010**: at Black Hat in Las Vegas, security researcher Barnaby Jack made two ATMs on stage spit out cash, one of them remotely, with a program called "Jackpot" that played a tune and flashed the word JACKPOT. He died in 2013 (TechCrunch 2026 calls him "the late"). In 2009 his Black Hat talk "Jackpotting Automated Teller Machines" was pulled at the last minute after the affected ATM vendor objected (The Register 30 Jun 2009; Computerworld 2010: "pulled after ATM vendors asked for more time to patch").

**S6 — Symantec, 2013**: Ploutus first spotted in Mexico in 2013 (later variant could be triggered by text message). FBI FLASH (S1) and The Hacker News (Feb 2026) repeat: first observed in Mexico in 2013.

**S7 — KrebsOnSecurity, 27 Jan 2018; US Secret Service press release, Jan 2018**: Secret Service warned US financial institutions; ATM makers' advisories said this was the first confirmed case of losses from these "logical attacks" in the US; Ploutus.D used; crews targeted stand-alone ATMs; "fraudsters dressed as ATM technicians" (Diebold Nixdorf memo via Krebs; Fortune 28 Jan 2018); the ATM "will appear Out of Service to potential customers" (Secret Service alert via Krebs); in past attacks the machines dispensed "40 bills every 23 seconds" (Secret Service alert via Newser/Washington Post); Reuters: over $1 million stolen in the first US cases. XFS: FBI quoted by The Hacker News, Feb 2026: Ploutus exploits XFS, the layer that instructs an ATM what to physically do (cross-vendor standard).

**S8 — FDIC Office of Inspector General, "ATM Jackpotting" alert (2026)**: FBI estimates ~700 instances and >$20 million in 2025; links the Secret Service alert "Uptick in ATM Jackpotting Attacks".

**S9 — US Attorney's Office, District of Massachusetts (reported by Yahoo / Hartford Courant, Feb 2026)**: two men charged in a New England jackpotting scheme, arrested in Augusta, Maine, after an attempted jackpotting; one is alleged to be connected to a jackpotting at an ATM in Norwich, Connecticut, on 31 December 2025.

**S10 — Moneywise / Yahoo, 2026**: more than $236,000 drained from ATMs across Harris County, Texas; no customer accounts compromised; ATM owners (often small businesses) are the direct victims.

**S11 — Payments Journal, 23 Feb 2026**: crews often open the cabinet with widely available generic keys (we say only "a key", as S2 shows).

## What we do NOT claim
- That the Wisconsin thefts are linked to the Nebraska cases (unknown).
- Any number of ATMs per state, any named bank or manufacturer.
- That anyone charged is guilty.
- That customers lose money from their accounts (they don't; the bank or ATM owner does).
