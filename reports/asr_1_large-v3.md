# ASR check (large-v3)

| line | result | differences (script → heard) | heard |
|---|---|---|---|
| a4_s2 | OK 1.00 |  | He moved in the highest circles of government and of business. |
| a4_s3 | OK 1.00 |  | He moved in the highest circles of government and of business. |
| a4_s4 | OK 1.00 |  | He moved in the highest circles of government and of business. |
| b1_s2 | OK 1.00 |  | According to the indictment, workers were trafficked into these compounds and forced to run scams. |
| b1_s3 | OK 1.00 |  | According to the indictment, workers were trafficked into these compounds and forced to run scams. |
| b1_s4 | OK 1.00 |  | According to the indictment, workers were trafficked into these compounds and forced to run scams. |
| f2_s2 | CHECK 0.96 | zhi → zhu | Chen Zhu is held in China, where he has also been charged. No verdict has been made public, his company denies the charges. |
| f2_s3 | CHECK 0.96 | zhi → ji | Chen Ji is held in China, where he has also been charged. No verdict has been made public. His company denies the charges. |
| f2_s4 | CHECK 0.96 | zhi → xi | Chen Xi is held in China, where he has also been charged. No verdict has been made public. His company denies the charges. |
| t1_s2 | OK 1.00 |  | In early January, a man was escorted off a plane in Beijing. Chinese state television filmed every step. |
| t1_s3 | OK 1.00 |  | In early January, a man was escorted off a plane in Beijing. Chinese state television filmed every step. |
| t1_s4 | OK 1.00 |  | In early January, a man was escorted off a plane in Beijing. Chinese state television filmed every step. |
| t3_s2 | BAD 0.78 | one hundred and twenty seven thousand → 127 000 | And in October the United States had announced that it held his money. 127,000 Bitcoin. |
| t3_s3 | BAD 0.78 | one hundred and twenty seven thousand → 127 000 | And in October the United States had announced that it held his money, 127,000 Bitcoin. |
| t3_s4 | BAD 0.78 | one hundred and twenty seven thousand → 127 000 | And in October, the United States had announced that it held his money. 127,000 Bitcoin. |

6 lines to look at

## Words heard with low confidence (p < 0.5)

| line | words |
|---|---|
| f2_s2 | Zhu@0.6s p0.26 |
| f2_s4 | Xi@0.6s p0.45 |
| t3_s2 | And@0.0s p0.47 |
