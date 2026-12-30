# ASR check (medium.en)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a1 | OK 1.00 |  | His name is Chen Zhi. Born in China, he built his fortune in Cambodia, and later held passports from several other countries. |
| a2 | BAD 0.88 | twenty fifteen → 2015 | Around 2015, he founded the Prince Group, property, banking, hotels, even aviation. |
| a3 | CHECK 0.95 | thirty → 30 | Officially, it was one of the biggest companies in the country, dozens of businesses in more than 30 countries. |
| a4 | OK 1.00 |  | He gave millions to charity. He collected business awards. He moved in the highest circles of government. |
| a5 | BAD 0.88 | one hundred → 100; pound → ∅; pound → ∅ | And in London, his companies bought a £100 million office tower in the city and a £12 million mansion. |
| a5b | OK 1.00 |  | Prosecutors say the money also bought yachts, private jets, luxury watches, and a Picasso through an auction house in New York. |
| a6 | OK 1.00 |  | But American prosecutors say the real business was somewhere else. |
| a7 | OK 1.00 |  | behind high walls and barbed wire in compounds across Cambodia. |
| b1 | OK 1.00 |  | According to the indictment, hundreds of workers were trafficked into these compounds and forced to run scams. |
| b2 | OK 1.00 |  | The scams are known as pig butchering. A stranger messages you, becomes your friend, then shows you an investment that only goes up. |
| b3 | OK 1.00 |  | Every deposit is real. Every profit on the screen is not. |
| b3b | BAD 0.85 | two hundred and fifty → 250 | Prosecutors say One Money Network in Brooklyn alone handled funds from more than 250 victims. |
| b4 | CHECK 0.94 | labour → labor | Prosecutors allege the compounds worked like violent labor camps, that people who caused trouble were beaten. |
| b5 | CHECK 0.91 | thirty → 30; dollars → ∅ | And that, at one point, the operation was bringing in more than $30 million a day. |
| b6 | CHECK 0.93 | zhi → ji | Chen Ji has denied all of this. The Prince Group calls the charges false. |
| b7 | OK 1.00 |  | But money on that scale has a problem. It has to look clean. |
| b8 | OK 1.00 |  | And according to prosecutors, one of the ways to clean it was a machine that makes money out of electricity. |
| d1 | OK 1.00 |  | Bitcoin mining, rooms full of computers, competing to secure the network. The winner gets brand new coins. |
| d2 | OK 1.00 |  | Brand new coins have no history, no victim, no trail. |
| d3 | CHECK 0.93 | twenty twenty → 2020; percent → ∅ | In 2020, one mining pool called Lubian controlled almost 6% of all the Bitcoin mining in the world. It ran machines in China and in Iran. |
| d4 | CHECK 0.96 | zhi's → ji's | The Justice Department says Lubian was part of Chen Ji's empire, and that scam money was turned into mining and mining into clean bitcoin. |
| d5 | OK 1.00 |  | Prosecutors quote him bragging about it. The profit, he allegedly said, is considerable, because there is no cost. |
| d6 | BAD 0.65 | twenty twenty lubian → 2020 ljublj n; a hundred thousand → 100 000 | By the end of 2020, Ljublján was sitting on well over 100,000 Bitcoin. |
| d7 | BAD 0.88 | twenty eighth → 28th | And then, on the 28th of December, almost all of it disappeared. |
| e1 | BAD 0.61 | one hundred and twenty seven thousand → 127 000; and a half → five; dollars → ∅ | 127,000 Bitcoin left Lubian's wallets. At the time, about $3.5 billion. |
| e2 | OK 1.00 |  | Nobody announced it. No police report. No headline. |
| e3 | OK 1.00 |  | Years later, blockchain investigators found a likely reason. The pool's private keys had been made with a weak random number generator. |
| e4 | OK 1.00 |  | Weak enough that someone with enough computing power could guess them. |
| e5 | OK 1.00 |  | What Lubian did next is still written on the blockchain. |
| e6 | OK 1.00 |  | It spent tens of thousands of dollars on hundreds of tiny transactions to the thief's addresses. Each one carried the same message. |
| e7 | OK 1.00 |  | Please return our funds, we'll pay a reward. |
| e8 | OK 1.00 |  | Nobody replied. Two months later, Lubian vanished from the network. |
| e9 | OK 1.00 |  | And the coins, they didn't move. For three and a half years they sat in the same wallets, untouched. |
| e10 | OK 1.00 |  | Most thieves cash out. These ones just waited. |
| e10b | OK 1.00 |  | Whoever held those keys was in no hurry at all. |
| f1 | BAD 0.83 | one hundred and twenty seven thousand → 127 000 | So, as of the end of December, 127,000 Bitcoin are held by the United States, the forfeiture is not final. |
| f2 | CHECK 0.94 | zhi → ji | Chen Ji is held in China, he has never been tried in public, his company denies the charges. |
| f3 | OK 1.00 |  | China says America stole the coins. America says it seized them lawfully. Neither has shown how the keys changed hands. |
| f4 | OK 1.00 |  | The victims are still waiting for a door that may or may not open. |
| f5 | BAD 0.89 | twenty twenty → 2020 | Somewhere, someone guessed a weak key in 2020. We still don't know who. |
| f6 | OK 1.00 |  | And the message is still there, written into the blockchain. Please return our funds. |
| f7 | OK 1.00 |  | This is Siphon Files. Every claim in this video is sourced in the description. |
| g1 | BAD 0.89 | twenty twenty four → 2024 | In the summer of 2024, the coins finally moved. Not to an exchange, just to new wallets. |
| g2 | CHECK 0.92 | twenty twenty five → 2025 | In August 2025, the tracking firm Arkham made the theft public, the biggest Bitcoin hack in history, it said, hidden for almost five years. |
| g3 | BAD 0.81 | the fourteenth of → 14; zhi → ji | Two months later, on 14 October, the Justice Department announced the charges against Chen Ji. |
| g4 | BAD 0.67 | one hundred and twenty seven thousand two hundred and seventy one → 127 271 | and it said the government already had the coins — 127,271 Bitcoin — in American custody. |
| g4b | BAD 0.83 | twenty five → 25; lubian → ljublj n | The indictment listed 25 wallet addresses. Blockchain analysts matched them to the coins that had left Ljublján. |
| g5 | BAD 0.70 | lubian → ljublj n; twenty twenty → 2020 | the same coins that had left Ljublján in 2020. |
| g6 | OK 1.00 |  | The Justice Department did not explain how it got them, or when. It has declined to say. |
| g7 | BAD 0.79 | twenty twenty five → 2025; centre → center | In November 2025, China's National Computer Virus Response Center published its own version. |
| g8 | CHECK 0.93 | twenty twenty → 2020 | It claimed the 2020 hack looked like the work of a state, possibly the United States. thieves, it said stealing from thieves. |
| g9 | OK 1.00 |  | The report did not mention the scam compounds. The Justice Department maintains the seizure was lawful. |
| g10 | OK 1.00 |  | And one analytics firm raised a third possibility that an unknown hacker took the coins first and investigators found them later. |
| g11 | OK 1.00 |  | Three versions. No proof made public for any of them. |
| h1 | BAD 0.88 | one hundred and forty → 140 | The same day as the charges, Washington and London sanctioned the Prince Group, more than 140 people, and companies. |
| h2 | BAD 0.85 | nineteen → 19; seventeen → 17 | In London, 19 properties were frozen. The office tower, the mansion, 17 flats. |
| h2b | OK 1.00 |  | Later, even a helicopter was frozen. |
| h3 | CHECK 0.93 | zhi → ji | Chen Ji was charged in New York, but he was not in New York. |
| h4 | CHECK 0.96 | sixth → 6th | On the 6th of January, Cambodia arrested him. It stripped him of his Cambodian citizenship. And the next day, it sent him not to America, but to China. |
| h5 | OK 1.00 |  | China's police say he will be prosecuted under Chinese law. As of the end of December, no public verdict has been announced. |
| h6 | OK 1.00 |  | and from a distance, his lawyers fight for the Bitcoin in an American court. |
| h7 | CHECK 0.95 | twenty twenty → 2020 | Their argument, the government has never explained how it took coins that sat still since 2020 and is using frauds from later years to justify keeping them. |
| h8 | CHECK 0.92 | prince → prints | The Prints Group calls the whole case cover for a giant cash grab. |
| k1 | OK 1.00 |  | So who gets the money? The people who lost it would seem like the obvious answer. |
| k2 | OK 1.00 |  | Hundreds of alleged victims hired lawyers. Lawyers for thousands of victims of Iranian terrorism filed claims as well. |
| k3 | OK 1.00 |  | In September, a federal judge in Brooklyn rejected nine victims who tried to fight for the coins. |
| k4 | OK 1.00 |  | They had lost real money, but they couldn't trace their money into these exact wallets, so in the eyes of the court, they had no claim to them. |
| k5 | OK 1.00 |  | The judge pointed them to another door. If the government wins, victims can ask the Justice Department for a share. It's called remission. And it isn't guaranteed. |
| k5b | OK 1.00 |  | And even then what victims receive depends on what the coins are worth when they are finally sold. |
| k6 | OK 1.00 |  | Others worry the coins could end up in America's new strategic Bitcoin reserve. The order that created it makes an exception for money owed to identifiable victims. |
| k7 | OK 1.00 |  | And while everyone argues, the pile keeps changing size. |
| k8 | BAD 0.70 | twenty twenty five → 2025; fifteen → 15; twenty twenty six → 2026; fifty thousand → 50 000 | In October 2025, it was worth 15 billion dollars. By late December 2026, with Bitcoin near 50,000, about 6 billion. |
| k9 | CHECK 0.96 | dollars → ∅ | $9 billion of value gone, without a single coin being spent. |
| t1 | BAD 0.89 | the seventh of → seven | On 7 January, a man was escorted off a plane in Beijing. Chinese state television filmed every step. |
| t2 | CHECK 0.95 | adviser → advisor | Three months earlier, he had been one of the most powerful businessmen in Cambodia, an advisor to the country's leaders, a philanthropist. |
| t3 | BAD 0.80 | one hundred and twenty seven thousand → 127 000 | And three months before that, the United States had announced that it held his money. 127,000 Bitcoin. |
| t4 | BAD 0.89 | fifteen → 15; dollars → ∅ | About $15 billion, the largest forfeiture in the history of the Justice Department. |
| t5 | OK 1.00 |  | But here is the part nobody has explained. Those coins had not moved in years. Nobody had broken into a bank. Nobody had seized a laptop. |
| t6 | OK 1.00 |  | So how did the American government end up holding the keys? |
| t7 | OK 1.00 |  | China has an answer, the Justice Department has another, and the man in handcuffs has a third. |
| t8 | OK 1.00 |  | This is the story of the biggest pile of seized money in history and of everyone who wants it. |

35 lines to look at

## Words heard with low confidence (p < 0.6)

| line | words |
|---|---|
| a3 | in@4.2s p0.56 |
| b2 | pig@1.1s p0.31 |
| b4 | allege@0.6s p0.54 |
| b6 | Ji@0.4s p0.37, Prince@2.2s p0.47 |
| b8 | And@0.0s p0.53 |
| d3 | Lubian@2.1s p0.46, Bitcoin@4.6s p0.45 |
| d4 | Lubian@1.3s p0.51, and@5.8s p0.54, bitcoin.@7.3s p0.44 |
| d5 | considerable,@4.2s p0.50 |
| d6 | Bitcoin.@4.1s p0.54 |
| e1 | Bitcoin@2.0s p0.53, Lubian's@2.6s p0.60 |
| e4 | Weak@0.0s p0.48 |
| e5 | Lubian@0.3s p0.49 |
| e9 | they@3.3s p0.59 |
| f1 | Bitcoin@4.3s p0.54 |
| f2 | Ji@0.4s p0.42 |
| f4 | The@0.0s p0.57 |
| f5 | Somewhere,@0.0s p0.46 |
| f6 | And@0.0s p0.48 |
| g2 | Arkham@2.6s p0.49, Bitcoin@4.8s p0.58 |
| g3 | Ji.@5.1s p0.57 |
| g4 | —@2.2s p0.20, Bitcoin@5.2s p0.59 |
| g8 | thieves,@4.9s p0.11 |
| g10 | that@2.7s p0.44 |
| h3 | Ji@0.4s p0.53 |
| h4 | the@0.3s p0.47 |
| h6 | Bitcoin@2.5s p0.57 |
| h7 | the@1.1s p0.42 |
| h8 | Group@0.6s p0.51 |
| k6 | Bitcoin@3.1s p0.48 |
| k8 | 15@2.4s p0.13 |
| t3 | Bitcoin.@5.8s p0.60 |
| t4 | About@0.0s p0.53 |
| t8 | and@3.1s p0.43 |
