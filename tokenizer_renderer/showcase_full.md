# Tokenizer showcase — all languages

### generic:en (generic smoke test)

**Source text (first 100 chars):**
> Hello world, this is a tokenizer test.

**Tachiwin (ours)** — 11 tokens, round-trip ✅
- ids: `[321, 5151, 9143, 12361, 878, 644, 24167, 1350, 9043, 654, 295]`
- tokens: `['H', 'elloĠ', 'world', ',ĠthisĠ', 'isĠ', 'aĠt', 'oken', 'iz', 'erĠt', 'est', '.']`
- decoded: `Hello world, this is a tokenizer test.`

**GPT-2** — 10 tokens, round-trip ✅
- ids: `[15496, 995, 11, 428, 318, 257, 11241, 7509, 1332, 13]`
- tokens: `['Hello', 'Ġworld', ',', 'Ġthis', 'Ġis', 'Ġa', 'Ġtoken', 'izer', 'Ġtest', '.']`
- decoded: `Hello world, this is a tokenizer test.`

**GPT-3.5 / GPT-4 (cl100k_base)** — 9 tokens, round-trip ✅
- ids: `[9906, 1917, 11, 420, 374, 264, 47058, 1296, 13]`
- tokens: `['Hello', ' world', ',', ' this', ' is', ' a', ' tokenizer', ' test', '.']`
- decoded: `Hello world, this is a tokenizer test.`

**GPT-4o / GPT-5.x (o200k_base)** — 9 tokens, round-trip ✅
- ids: `[13225, 2375, 11, 495, 382, 261, 99665, 1746, 13]`
- tokens: `['Hello', ' world', ',', ' this', ' is', ' a', ' tokenizer', ' test', '.']`
- decoded: `Hello world, this is a tokenizer test.`

**Gemma 4** — 9 tokens, round-trip ✅
- ids: `[9259, 1902, 236764, 672, 563, 496, 92875, 1594, 236761]`
- tokens: `['Hello', '▁world', ',', '▁this', '▁is', '▁a', '▁tokenizer', '▁test', '.']`
- decoded: `Hello world, this is a tokenizer test.`

**Meta Muse Glimmer** — 9 tokens, round-trip ✅
- ids: `[19873, 3817, 24, 544, 373, 262, 94156, 1600, 26]`
- tokens: `['Hello', 'Ġworld', ',', 'Ġthis', 'Ġis', 'Ġa', 'Ġtokenizer', 'Ġtest', '.']`
- decoded: `Hello world, this is a tokenizer test.`

**Mistral Large 3** — 11 tokens, round-trip ❌
- ids: `[1072, 8536, 3011, 91993, 1275, 1269, 6661, 1518, 1814, 1372, 1046]`
- tokens: `['H', 'ellow', 'orld', ',this', 'is', 'at', 'oken', 'iz', 'ert', 'est', '.']`
- decoded: `Helloworld,thisisatokenizertest.`

**Qwen3.8** — 9 tokens, round-trip ✅
- ids: `[9419, 1814, 11, 411, 369, 264, 44424, 1228, 13]`
- tokens: `['Hello', 'Ġworld', ',', 'Ġthis', 'Ġis', 'Ġa', 'Ġtokenizer', 'Ġtest', '.']`
- decoded: `Hello world, this is a tokenizer test.`

**DeepSeek-V4-Flash** — 10 tokens, round-trip ✅
- ids: `[19923, 2058, 14, 566, 344, 260, 17840, 9160, 1950, 16]`
- tokens: `['Hello', 'Ġworld', ',', 'Ġthis', 'Ġis', 'Ġa', 'Ġtoken', 'izer', 'Ġtest', '.']`
- decoded: `Hello world, this is a tokenizer test.`

**GLM-5.2** — 9 tokens, round-trip ✅
- ids: `[9703, 1879, 11, 419, 374, 264, 45681, 1273, 13]`
- tokens: `['Hello', 'Ġworld', ',', 'Ġthis', 'Ġis', 'Ġa', 'Ġtokenizer', 'Ġtest', '.']`
- decoded: `Hello world, this is a tokenizer test.`

**Kimi K2.6** — 9 tokens, round-trip ✅
- ids: `[19180, 2695, 11, 566, 387, 261, 69770, 1812, 13]`
- tokens: `['Hello', 'Ġworld', ',', 'Ġthis', 'Ġis', 'Ġa', 'Ġtokenizer', 'Ġtest', '.']`
- decoded: `Hello world, this is a tokenizer test.`

**NLLB-200** — 11 tokens, round-trip ✅
- ids: `[94124, 15697, 248079, 3423, 248, 9, 1776, 430, 2501, 7356, 248075]`
- tokens: `['▁Hello', '▁world', ',', '▁this', '▁is', '▁a', '▁tok', 'eni', 'zer', '▁test', '.']`
- decoded: `Hello world, this is a tokenizer test.`

**ByT5 (pure byte-level)** — 38 tokens, round-trip ✅
- ids: `[75, 104, 111, 111, 114, 35, 122, 114, 117, 111, 103, 47, 35, 119, 107, 108, 118, 35, 108, 118, 35, 100, 35, 119, 114, 110, 104, 113, 108, 125, 104, 117, 35, 119, 104, 118, 119, 49]`
- tokens: `['H', 'e', 'l', 'l', 'o', ' ', 'w', 'o', 'r', 'l', 'd', ',', ' ', 't', 'h', 'i', 's', ' ', 'i', 's', ' ', 'a', ' ', 't', 'o', 'k', 'e', 'n', 'i', 'z', 'e', 'r', ' ', 't', 'e', 's', 't', '.']`
- decoded: `Hello world, this is a tokenizer test.`

---
### generic:es (generic smoke test)

**Source text (first 100 chars):**
> Hola mundo, esta es una prueba del tokenizador.

**Tachiwin (ours)** — 11 tokens, round-trip ✅
- ids: `[38494, 46752, 713, 2964, 610, 3802, 15812, 21738, 24167, 1350, 53353]`
- tokens: `['HolaĠ', 'mund', 'o,Ġ', 'estaĠ', 'esĠ', 'unaĠp', 'rueb', 'aĠdelĠt', 'oken', 'iz', 'ador.']`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

**GPT-2** — 18 tokens, round-trip ✅
- ids: `[39, 5708, 27943, 78, 11, 1556, 64, 1658, 555, 64, 778, 518, 7012, 1619, 11241, 528, 7079, 13]`
- tokens: `['H', 'ola', 'Ġmund', 'o', ',', 'Ġest', 'a', 'Ġes', 'Ġun', 'a', 'Ġpr', 'ue', 'ba', 'Ġdel', 'Ġtoken', 'iz', 'ador', '.']`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

**GPT-3.5 / GPT-4 (cl100k_base)** — 11 tokens, round-trip ✅
- ids: `[69112, 29452, 11, 15491, 1560, 5203, 76090, 1624, 4037, 91689, 13]`
- tokens: `['Hola', ' mundo', ',', ' esta', ' es', ' una', ' prueba', ' del', ' token', 'izador', '.']`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

**GPT-4o / GPT-5.x (o200k_base)** — 11 tokens, round-trip ✅
- ids: `[49864, 10225, 11, 6476, 878, 1969, 49548, 1083, 6602, 73252, 13]`
- tokens: `['Hola', ' mundo', ',', ' esta', ' es', ' una', ' prueba', ' del', ' token', 'izador', '.']`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

**Gemma 4** — 11 tokens, round-trip ✅
- ids: `[21529, 13812, 236764, 6820, 1115, 1985, 47066, 1162, 8369, 98158, 236761]`
- tokens: `['Hola', '▁mundo', ',', '▁esta', '▁es', '▁una', '▁prueba', '▁del', '▁token', 'izador', '.']`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

**Meta Muse Glimmer** — 11 tokens, round-trip ✅
- ids: `[143923, 12295, 24, 7221, 957, 1703, 43568, 930, 7233, 82388, 26]`
- tokens: `['Hola', 'Ġmundo', ',', 'Ġesta', 'Ġes', 'Ġuna', 'Ġprueba', 'Ġdel', 'Ġtoken', 'izador', '.']`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

**Mistral Large 3** — 14 tokens, round-trip ❌
- ids: `[96873, 1325, 7104, 1044, 6492, 1264, 1384, 1466, 1114, 20237, 17204, 15017, 129223, 1046]`
- tokens: `['Hol', 'am', 'undo', ',', 'esta', 'es', 'un', 'ap', 'r', 'ueb', 'adel', 'token', 'izador', '.']`
- decoded: `Holamundo,estaesunapruebadeltokenizador.`

**Qwen3.8** — 11 tokens, round-trip ✅
- ids: `[65717, 27429, 11, 14699, 1477, 4931, 72438, 1538, 3817, 87472, 13]`
- tokens: `['Hola', 'Ġmundo', ',', 'Ġesta', 'Ġes', 'Ġuna', 'Ġprueba', 'Ġdel', 'Ġtoken', 'izador', '.']`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

**DeepSeek-V4-Flash** — 13 tokens, round-trip ✅
- ids: `[42, 7621, 24121, 14, 16542, 1650, 3919, 99086, 1543, 17840, 571, 9253, 16]`
- tokens: `['H', 'ola', 'Ġmundo', ',', 'Ġesta', 'Ġes', 'Ġuna', 'Ġprueba', 'Ġdel', 'Ġtoken', 'iz', 'ador', '.']`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

**GLM-5.2** — 11 tokens, round-trip ✅
- ids: `[67518, 28253, 11, 15128, 1531, 5093, 74401, 1594, 3950, 89840, 13]`
- tokens: `['Hola', 'Ġmundo', ',', 'Ġesta', 'Ġes', 'Ġuna', 'Ġprueba', 'Ġdel', 'Ġtoken', 'izador', '.']`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

**Kimi K2.6** — 14 tokens, round-trip ✅
- ids: `[39, 12272, 110290, 11, 59776, 4072, 13849, 1168, 120706, 2441, 7652, 584, 14593, 13]`
- tokens: `['H', 'ola', 'Ġmundo', ',', 'Ġesta', 'Ġes', 'Ġuna', 'Ġpr', 'ueba', 'Ġdel', 'Ġtoken', 'iz', 'ador', '.']`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

**NLLB-200** — 12 tokens, round-trip ✅
- ids: `[199128, 12656, 248079, 3788, 335, 1125, 106310, 597, 1776, 35515, 6286, 248075]`
- tokens: `['▁Hola', '▁mundo', ',', '▁esta', '▁es', '▁una', '▁prueba', '▁del', '▁tok', 'eniz', 'ador', '.']`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

**ByT5 (pure byte-level)** — 47 tokens, round-trip ✅
- ids: `[75, 114, 111, 100, 35, 112, 120, 113, 103, 114, 47, 35, 104, 118, 119, 100, 35, 104, 118, 35, 120, 113, 100, 35, 115, 117, 120, 104, 101, 100, 35, 103, 104, 111, 35, 119, 114, 110, 104, 113] ...`
- tokens: `['H', 'o', 'l', 'a', ' ', 'm', 'u', 'n', 'd', 'o', ',', ' ', 'e', 's', 't', 'a', ' ', 'e', 's', ' ', 'u', 'n', 'a', ' ', 'p', 'r', 'u', 'e', 'b', 'a', ' ', 'd', 'e', 'l', ' ', 't', 'o', 'k', 'e', 'n'] ...`
- decoded: `Hola mundo, esta es una prueba del tokenizador.`

---
### generic:code (generic smoke test)

**Source text (first 100 chars):**
> def foo(x): return x + 1

**Tachiwin (ours)** — 8 tokens, round-trip ✅
- ids: `[2773, 774, 1283, 33877, 10371, 3099, 2174, 44054]`
- tokens: `['def', 'Ġf', 'oo', '(x', '):Ġ', 'retur', 'nĠx', 'Ġ+Ġ1']`
- decoded: `def foo(x): return x + 1`

**GPT-2** — 9 tokens, round-trip ✅
- ids: `[4299, 22944, 7, 87, 2599, 1441, 2124, 1343, 352]`
- tokens: `['def', 'Ġfoo', '(', 'x', '):', 'Ġreturn', 'Ġx', 'Ġ+', 'Ġ1']`
- decoded: `def foo(x): return x + 1`

**GPT-3.5 / GPT-4 (cl100k_base)** — 9 tokens, round-trip ✅
- ids: `[755, 15586, 2120, 1680, 471, 865, 489, 220, 16]`
- tokens: `['def', ' foo', '(x', '):', ' return', ' x', ' +', ' ', '1']`
- decoded: `def foo(x): return x + 1`

**GPT-4o / GPT-5.x (o200k_base)** — 9 tokens, round-trip ✅
- ids: `[1314, 30551, 4061, 3127, 622, 1215, 659, 220, 16]`
- tokens: `['def', ' foo', '(x', '):', ' return', ' x', ' +', ' ', '1']`
- decoded: `def foo(x): return x + 1`

**Gemma 4** — 10 tokens, round-trip ✅
- ids: `[2063, 46293, 236769, 236781, 1473, 994, 1123, 900, 236743, 236770]`
- tokens: `['def', '▁foo', '(', 'x', '):', '▁return', '▁x', '▁+', '▁', '1']`
- decoded: `def foo(x): return x + 1`

**Meta Muse Glimmer** — 9 tokens, round-trip ✅
- ids: `[1251, 31360, 2595, 2513, 677, 831, 584, 220, 29]`
- tokens: `['def', 'Ġfoo', '(x', '):', 'Ġreturn', 'Ġx', 'Ġ+', 'Ġ', '1']`
- decoded: `def foo(x): return x + 1`

**Mistral Large 3** — 9 tokens, round-trip ❌
- ids: `[1558, 1609, 12078, 4790, 4244, 3004, 1120, 1043, 1049]`
- tokens: `['de', 'ff', 'oo', '(x', '):', 'return', 'x', '+', '1']`
- decoded: `deffoo(x):returnx+1`

**Qwen3.8** — 9 tokens, round-trip ✅
- ids: `[727, 14785, 2007, 1590, 460, 830, 478, 220, 16]`
- tokens: `['def', 'Ġfoo', '(x', '):', 'Ġreturn', 'Ġx', 'Ġ+', 'Ġ', '1']`
- decoded: `def foo(x): return x + 1`

**DeepSeek-V4-Flash** — 9 tokens, round-trip ✅
- ids: `[3465, 52735, 4042, 2605, 1354, 1527, 940, 223, 19]`
- tokens: `['def', 'Ġfoo', '(x', '):', 'Ġreturn', 'Ġx', 'Ġ+', 'Ġ', '1']`
- decoded: `def foo(x): return x + 1`

**GLM-5.2** — 9 tokens, round-trip ✅
- ids: `[750, 15217, 2075, 1648, 470, 856, 488, 220, 16]`
- tokens: `['def', 'Ġfoo', '(x', '):', 'Ġreturn', 'Ġx', 'Ġ+', 'Ġ', '1']`
- decoded: `def foo(x): return x + 1`

**Kimi K2.6** — 9 tokens, round-trip ✅
- ids: `[1166, 21633, 3940, 3118, 745, 1288, 715, 220, 16]`
- tokens: `['def', 'Ġfoo', '(x', '):', 'Ġreturn', 'Ġx', 'Ġ+', 'Ġ', '1']`
- decoded: `def foo(x): return x + 1`

**NLLB-200** — 9 tokens, round-trip ✅
- ids: `[9274, 58792, 248168, 248153, 9481, 51265, 397, 7662, 94]`
- tokens: `['▁def', '▁foo', '(', 'x', '):', '▁return', '▁x', '▁+', '▁1']`
- decoded: `def foo(x): return x + 1`

**ByT5 (pure byte-level)** — 24 tokens, round-trip ✅
- ids: `[103, 104, 105, 35, 105, 114, 114, 43, 123, 44, 61, 35, 117, 104, 119, 120, 117, 113, 35, 123, 35, 46, 35, 52]`
- tokens: `['d', 'e', 'f', ' ', 'f', 'o', 'o', '(', 'x', ')', ':', ' ', 'r', 'e', 't', 'u', 'r', 'n', ' ', 'x', ' ', '+', ' ', '1']`
- decoded: `def foo(x): return x + 1`

---
### generic:accents (generic smoke test)

**Source text (first 100 chars):**
> áéíóú ü ñ ¿¡

**Tachiwin (ours)** — 9 tokens, round-trip ✅
- ids: `[556, 591, 565, 589, 1568, 739, 983, 6133, 1301]`
- tokens: `['Ã¡', 'Ã©', 'ÃŃ', 'Ã³', 'ÃºĠ', 'Ã¼', 'ĠÃ±', 'ĠÂ¿', 'Â¡']`
- decoded: `áéíóú ü ñ ¿¡`

**GPT-2** — 13 tokens, round-trip ✅
- ids: `[6557, 2634, 8836, 10205, 21356, 6184, 120, 6184, 109, 1587, 123, 126, 94]`
- tokens: `['Ã¡', 'Ã©', 'ÃŃ', 'Ã³', 'Ãº', 'ĠÃ', '¼', 'ĠÃ', '±', 'ĠÂ', '¿', 'Â', '¡']`
- decoded: `áéíóú ü ñ ¿¡`

**GPT-3.5 / GPT-4 (cl100k_base)** — 10 tokens, round-trip ✅
- ids: `[1995, 978, 2483, 1832, 6792, 10709, 1717, 109, 29386, 40932]`
- tokens: `['á', 'é', 'í', 'ó', 'ú', ' ü', ' �', '�', ' ¿', '¡']`
- decoded: `áéíóú ü ñ ¿¡`

**GPT-4o / GPT-5.x (o200k_base)** — 9 tokens, round-trip ✅
- ids: `[449, 377, 556, 531, 1042, 3318, 47973, 12873, 20407]`
- tokens: `['á', 'é', 'í', 'ó', 'ú', ' ü', ' ñ', ' ¿', '¡']`
- decoded: `áéíóú ü ñ ¿¡`

**Gemma 4** — 9 tokens, round-trip ✅
- ids: `[236898, 236859, 236928, 236916, 237066, 4741, 131079, 7196, 238631]`
- tokens: `['á', 'é', 'í', 'ó', 'ú', '▁ü', '▁ñ', '▁¿', '¡']`
- decoded: `áéíóú ü ñ ¿¡`

**Meta Muse Glimmer** — 9 tokens, round-trip ✅
- ids: `[463, 397, 561, 507, 1270, 3258, 131440, 12078, 20972]`
- tokens: `['Ã¡', 'Ã©', 'ÃŃ', 'Ã³', 'Ãº', 'ĠÃ¼', 'ĠÃ±', 'ĠÂ¿', 'Â¡']`
- decoded: `áéíóú ü ñ ¿¡`

**Mistral Large 3** — 9 tokens, round-trip ❌
- ids: `[1225, 1233, 1237, 1243, 1250, 1252, 1241, 1191, 1161]`
- tokens: `['á', 'é', 'í', 'ó', 'ú', 'ü', 'ñ', '¿', '¡']`
- decoded: `áéíóúüñ¿¡`

**Qwen3.8** — 10 tokens, round-trip ✅
- ids: `[1886, 933, 2347, 1731, 6445, 10176, 1624, 109, 27368, 38511]`
- tokens: `['Ã¡', 'Ã©', 'ÃŃ', 'Ã³', 'Ãº', 'ĠÃ¼', 'ĠÃ', '±', 'ĠÂ¿', 'Â¡']`
- decoded: `áéíóú ü ñ ¿¡`

**DeepSeek-V4-Flash** — 9 tokens, round-trip ✅
- ids: `[973, 619, 1033, 1109, 4180, 10943, 110007, 21075, 53403]`
- tokens: `['Ã¡', 'Ã©', 'ÃŃ', 'Ã³', 'Ãº', 'ĠÃ¼', 'ĠÃ±', 'ĠÂ¿', 'Â¡']`
- decoded: `áéíóú ü ñ ¿¡`

**GLM-5.2** — 10 tokens, round-trip ✅
- ids: `[1953, 963, 2426, 1794, 6654, 10484, 1683, 109, 28189, 39616]`
- tokens: `['Ã¡', 'Ã©', 'ÃŃ', 'Ã³', 'Ãº', 'ĠÃ¼', 'ĠÃ', '±', 'ĠÂ¿', 'Â¡']`
- decoded: `áéíóú ü ñ ¿¡`

**Kimi K2.6** — 10 tokens, round-trip ✅
- ids: `[3187, 1941, 3831, 3752, 9654, 20824, 3648, 109, 159006, 88465]`
- tokens: `['Ã¡', 'Ã©', 'ÃŃ', 'Ã³', 'Ãº', 'ĠÃ¼', 'ĠÃ', '±', 'ĠÂ¿', 'Â¡']`
- decoded: `áéíóú ü ñ ¿¡`

**NLLB-200** — 9 tokens, round-trip ✅
- ids: `[944, 248132, 248159, 248179, 248255, 1270, 2407, 2247, 249934]`
- tokens: `['▁á', 'é', 'í', 'ó', 'ú', '▁ü', '▁ñ', '▁¿', '¡']`
- decoded: `áéíóú ü ñ ¿¡`

**ByT5 (pure byte-level)** — 21 tokens, round-trip ✅
- ids: `[198, 164, 198, 172, 198, 176, 198, 182, 198, 189, 35, 198, 191, 35, 198, 180, 35, 197, 194, 197, 164]`
- tokens: `['Ã', '¡', 'Ã', '©', 'Ã', '\xad', 'Ã', '³', 'Ã', 'º', ' ', 'Ã', '¼', ' ', 'Ã', '±', ' ', 'Â', '¿', 'Â', '¡']`
- decoded: `áéíóú ü ñ ¿¡`

---
### generic:emoji (generic smoke test)

**Source text (first 100 chars):**
> 😀 🦡 🌎

**Tachiwin (ours)** — 10 tokens, round-trip ✅
- ids: `[47339, 504, 502, 13692, 381, 376, 502, 13692, 516, 518]`
- tokens: `['ðŁĺ', 'Ģ', 'Ġ', 'ðŁ', '¦', '¡', 'Ġ', 'ðŁ', 'Į', 'İ']`
- decoded: `😀 🦡 🌎`

**GPT-2** — 8 tokens, round-trip ✅
- ids: `[47249, 222, 12520, 99, 94, 12520, 234, 236]`
- tokens: `['ðŁĺ', 'Ģ', 'ĠðŁ', '¦', '¡', 'ĠðŁ', 'Į', 'İ']`
- decoded: `😀 🦡 🌎`

**GPT-3.5 / GPT-4 (cl100k_base)** — 8 tokens, round-trip ✅
- ids: `[76460, 222, 11410, 99, 94, 11410, 234, 236]`
- tokens: `['�', '�', ' �', '�', '�', ' �', '�', '�']`
- decoded: `😀 🦡 🌎`

**GPT-4o / GPT-5.x (o200k_base)** — 6 tokens, round-trip ✅
- ids: `[84083, 9552, 99, 94, 130321, 236]`
- tokens: `['😀', ' �', '�', '�', ' �', '�']`
- decoded: `😀 🦡 🌎`

**Gemma 4** — 8 tokens, round-trip ✅
- ids: `[242398, 236743, 478, 397, 404, 399, 236743, 245191]`
- tokens: `['😀', '▁', '<0xF0>', '<0x9F>', '<0xA6>', '<0xA1>', '▁', '🌎']`
- decoded: `😀 🦡 🌎`

**Meta Muse Glimmer** — 7 tokens, round-trip ✅
- ids: `[80883, 222, 9522, 112, 107, 85275, 236]`
- tokens: `['ðŁĺ', 'Ģ', 'ĠðŁ', '¦', '¡', 'ĠðŁĮ', 'İ']`
- decoded: `😀 🦡 🌎`

**Mistral Large 3** — 0 tokens, round-trip ❌
- ids: `[]`
- tokens: `[]`
- decoded: ``

**Qwen3.8** — 7 tokens, round-trip ✅
- ids: `[169706, 10838, 99, 94, 10838, 234, 236]`
- tokens: `['ðŁĺĢ', 'ĠðŁ', '¦', '¡', 'ĠðŁ', 'Į', 'İ']`
- decoded: `😀 🦡 🌎`

**DeepSeek-V4-Flash** — 7 tokens, round-trip ✅
- ids: `[28927, 225, 7351, 102, 97, 73369, 239]`
- tokens: `['ðŁĺ', 'Ģ', 'ĠðŁ', '¦', '¡', 'ĠðŁĮ', 'İ']`
- decoded: `😀 🦡 🌎`

**GLM-5.2** — 7 tokens, round-trip ✅
- ids: `[152336, 11157, 99, 94, 11157, 234, 236]`
- tokens: `['ðŁĺĢ', 'ĠðŁ', '¦', '¡', 'ĠðŁ', 'Į', 'İ']`
- decoded: `😀 🦡 🌎`

**Kimi K2.6** — 8 tokens, round-trip ✅
- ids: `[134750, 222, 17137, 99, 94, 17137, 234, 236]`
- tokens: `['ðŁĺ', 'Ģ', 'ĠðŁ', '¦', '¡', 'ĠðŁ', 'Į', 'İ']`
- decoded: `😀 🦡 🌎`

**NLLB-200** — 5 tokens, round-trip ❌
- ids: `[49999, 248059, 3, 248059, 3]`
- tokens: `['▁😀', '▁', '<unk>', '▁', '<unk>']`
- decoded: `😀 <unk> <unk>`

**ByT5 (pure byte-level)** — 14 tokens, round-trip ✅
- ids: `[243, 162, 155, 131, 35, 243, 162, 169, 164, 35, 243, 162, 143, 145]`
- tokens: `['ð', '\x9f', '\x98', '\x80', ' ', 'ð', '\x9f', '¦', '¡', ' ', 'ð', '\x9f', '\x8c', '\x8e']`
- decoded: `😀 🦡 🌎`

---
### amu — Ñomndaa, Ñomndaa Suljaaꞌ

**Source text (first 100 chars):**
> Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …

**Tachiwin (ours)** — 27 tokens, round-trip ✅
- ids: `[8154, 40775, 42545, 63224, 8020, 1022, 28265, 983, 58098, 1351, 10570, 3346, 10107, 945, 662, 1480, 9403, 22805, 15072, 3963, 1951, 38688, 3199, 6276, 366, 22298, 1506]`
- tokens: `['Tu', 'aâģ¿êŀĮĠnêŀĮaâģ¿Ġn', 'aĠCon', 'êŀĮaĠts', 'êŀĮiaâģ¿', 'ĠT', 'yuasndaêŀĮ', 'ĠÃ±', 'jaêŀĮn', 'aêŀĮĠn', 'jiĠn', 'aĠC', 'oty', 'iÃ±', 'om', 'êŀĮĠn', 'êŀĮaâģ¿Ġn', 'aquiêŀĮ', 'Ġtsj', 'omĠn', 'naêŀĮ', 'xuaâģ¿', 'eĠcu', 'iĠT', 'u', 'aâģ¿êŀĮĠ', 'âĢ¦']`
- decoded: `Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …`

**GPT-2** — 90 tokens, round-trip ✅
- ids: `[51, 6413, 46256, 123, 166, 252, 234, 299, 166, 252, 234, 64, 46256, 123, 12385, 1482, 166, 252, 234, 64, 40379, 166, 252, 234, 544, 46256, 123, 7039, 84, 292, 45658, 166, 252, 234, 6184, 109, 6592, 166, 252, 234] ...`
- tokens: `['T', 'ua', 'âģ', '¿', 'ê', 'ŀ', 'Į', 'Ġn', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġna', 'ĠCon', 'ê', 'ŀ', 'Į', 'a', 'Ġts', 'ê', 'ŀ', 'Į', 'ia', 'âģ', '¿', 'ĠTy', 'u', 'as', 'nda', 'ê', 'ŀ', 'Į', 'ĠÃ', '±', 'ja', 'ê', 'ŀ', 'Į'] ...`
- decoded: `Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 87 tokens, round-trip ✅
- ids: `[51, 4381, 53233, 123, 166, 252, 234, 308, 166, 252, 234, 64, 53233, 123, 4415, 1221, 166, 252, 234, 64, 10814, 166, 252, 234, 689, 53233, 123, 14221, 84, 300, 28996, 166, 252, 234, 1717, 109, 5697, 166, 252, 234] ...`
- tokens: `['T', 'ua', '�', '�', '�', '�', '�', ' n', '�', '�', '�', 'a', '�', '�', ' na', ' Con', '�', '�', '�', 'a', ' ts', '�', '�', '�', 'ia', '�', '�', ' Ty', 'u', 'as', 'nda', '�', '�', '�', ' �', '�', 'ja', '�', '�', '�'] ...`
- decoded: `Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …`

**GPT-4o / GPT-5.x (o200k_base)** — 84 tokens, round-trip ✅
- ids: `[51, 2425, 37127, 123, 166, 252, 234, 297, 166, 252, 234, 64, 37127, 123, 898, 1532, 166, 252, 234, 64, 6601, 166, 252, 234, 535, 37127, 123, 21970, 25728, 23149, 166, 252, 234, 47973, 2067, 166, 252, 234, 1503, 166] ...`
- tokens: `['T', 'ua', '�', '�', '�', '�', '�', ' n', '�', '�', '�', 'a', '�', '�', ' na', ' Con', '�', '�', '�', 'a', ' ts', '�', '�', '�', 'ia', '�', '�', ' Ty', 'uas', 'nda', '�', '�', '�', ' ñ', 'ja', '�', '�', '�', 'na', '�'] ...`
- decoded: `Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …`

**Gemma 4** — 54 tokens, round-trip ✅
- ids: `[236774, 3271, 243698, 243265, 538, 243265, 236746, 243698, 1784, 1700, 243265, 236746, 24696, 243265, 722, 243698, 20876, 43520, 27424, 243265, 131079, 2489, 243265, 1789, 243265, 538, 5573, 1784, 32352, 18846, 237168, 542, 243265, 538, 243265, 236746, 243698, 1784, 28539, 243265] ...`
- tokens: `['T', 'ua', 'ⁿ', 'ꞌ', '▁n', 'ꞌ', 'a', 'ⁿ', '▁na', '▁Con', 'ꞌ', 'a', '▁ts', 'ꞌ', 'ia', 'ⁿ', '▁Ty', 'uas', 'nda', 'ꞌ', '▁ñ', 'ja', 'ꞌ', 'na', 'ꞌ', '▁n', 'ji', '▁na', '▁Cot', 'yi', 'ñ', 'om', 'ꞌ', '▁n', 'ꞌ', 'a', 'ⁿ', '▁na', 'qui', 'ꞌ'] ...`
- decoded: `Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …`

**Meta Muse Glimmer** — 85 tokens, round-trip ✅
- ids: `[64, 2563, 14234, 136, 177, 252, 234, 307, 177, 252, 234, 77, 14234, 136, 1181, 1277, 177, 252, 234, 77, 15588, 177, 252, 234, 501, 14234, 136, 22907, 22627, 49297, 177, 252, 234, 131440, 2085, 177, 252, 234, 1499, 177] ...`
- tokens: `['T', 'ua', 'âģ', '¿', 'ê', 'ŀ', 'Į', 'Ġn', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġna', 'ĠCon', 'ê', 'ŀ', 'Į', 'a', 'Ġts', 'ê', 'ŀ', 'Į', 'ia', 'âģ', '¿', 'ĠTy', 'uas', 'nda', 'ê', 'ŀ', 'Į', 'ĠÃ±', 'ja', 'ê', 'ŀ', 'Į', 'na', 'ê'] ...`
- decoded: `Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …`

**Mistral Large 3** — 32 tokens, round-trip ❌
- ids: `[1084, 6446, 3088, 2590, 2476, 1485, 59389, 26793, 30990, 1241, 12742, 24326, 2208, 1067, 1360, 15958, 1241, 1313, 1110, 3088, 1348, 2383, 1106, 1313, 1110, 2302, 1120, 4037, 2025, 2386, 1084, 4037]`
- tokens: `['T', 'uan', 'ana', 'Con', 'ats', 'ia', 'Ty', 'uas', 'nda', 'ñ', 'jan', 'anj', 'ina', 'C', 'ot', 'yi', 'ñ', 'om', 'n', 'ana', 'qu', 'its', 'j', 'om', 'n', 'na', 'x', 'ua', 'ec', 'ui', 'T', 'ua']`
- decoded: `TuananaConatsiaTyuasndañjananjinaCotyiñomnanaquitsjomnnaxuaecuiTua`

**Qwen3.8** — 85 tokens, round-trip ✅
- ids: `[51, 4144, 50382, 123, 166, 252, 234, 307, 166, 252, 234, 64, 50382, 123, 4176, 1160, 166, 252, 234, 64, 10277, 166, 252, 234, 667, 50382, 123, 13498, 153598, 26991, 166, 252, 234, 1624, 109, 5405, 166, 252, 234, 3267] ...`
- tokens: `['T', 'ua', 'âģ', '¿', 'ê', 'ŀ', 'Į', 'Ġn', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġna', 'ĠCon', 'ê', 'ŀ', 'Į', 'a', 'Ġts', 'ê', 'ŀ', 'Į', 'ia', 'âģ', '¿', 'ĠTy', 'uas', 'nda', 'ê', 'ŀ', 'Į', 'ĠÃ', '±', 'ja', 'ê', 'ŀ', 'Į', 'na'] ...`
- decoded: `Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …`

**DeepSeek-V4-Flash** — 80 tokens, round-trip ✅
- ids: `[54, 5207, 102359, 169, 255, 237, 313, 169, 255, 237, 67, 102359, 3119, 1791, 169, 255, 237, 67, 30060, 169, 255, 237, 601, 102359, 26317, 58985, 40826, 169, 255, 237, 110007, 5154, 169, 255, 237, 2720, 169, 255, 237, 313] ...`
- tokens: `['T', 'ua', 'âģ¿', 'ê', 'ŀ', 'Į', 'Ġn', 'ê', 'ŀ', 'Į', 'a', 'âģ¿', 'Ġna', 'ĠCon', 'ê', 'ŀ', 'Į', 'a', 'Ġts', 'ê', 'ŀ', 'Į', 'ia', 'âģ¿', 'ĠTy', 'uas', 'nda', 'ê', 'ŀ', 'Į', 'ĠÃ±', 'ja', 'ê', 'ŀ', 'Į', 'na', 'ê', 'ŀ', 'Į', 'Ġn'] ...`
- decoded: `Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …`

**GLM-5.2** — 87 tokens, round-trip ✅
- ids: `[51, 4284, 51791, 123, 166, 252, 234, 308, 166, 252, 234, 64, 51791, 123, 4317, 1200, 166, 252, 234, 64, 10586, 166, 252, 234, 685, 51791, 123, 13888, 84, 300, 27801, 166, 252, 234, 1683, 109, 5580, 166, 252, 234] ...`
- tokens: `['T', 'ua', 'âģ', '¿', 'ê', 'ŀ', 'Į', 'Ġn', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġna', 'ĠCon', 'ê', 'ŀ', 'Į', 'a', 'Ġts', 'ê', 'ŀ', 'Į', 'ia', 'âģ', '¿', 'ĠTy', 'u', 'as', 'nda', 'ê', 'ŀ', 'Į', 'ĠÃ', '±', 'ja', 'ê', 'ŀ', 'Į'] ...`
- decoded: `Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …`

**Kimi K2.6** — 88 tokens, round-trip ✅
- ids: `[51, 6972, 26850, 123, 166, 252, 234, 326, 166, 252, 234, 64, 26850, 123, 7915, 2248, 166, 252, 234, 64, 15883, 166, 252, 234, 985, 26850, 123, 24990, 84, 314, 31072, 166, 252, 234, 3648, 109, 8647, 166, 252, 234] ...`
- tokens: `['T', 'ua', 'âģ', '¿', 'ê', 'ŀ', 'Į', 'Ġn', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġna', 'ĠCon', 'ê', 'ŀ', 'Į', 'a', 'Ġts', 'ê', 'ŀ', 'Į', 'ia', 'âģ', '¿', 'ĠTy', 'u', 'as', 'nda', 'ê', 'ŀ', 'Į', 'ĠÃ', '±', 'ja', 'ê', 'ŀ', 'Į'] ...`
- decoded: `Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …`

**NLLB-200** — 43 tokens, round-trip ❌
- ids: `[176373, 252109, 160123, 4, 62, 3069, 252109, 248060, 863, 252109, 28324, 109, 1928, 32, 6486, 252109, 2407, 197, 252109, 169, 252109, 22497, 62, 247072, 486, 248428, 58, 252109, 160123, 4, 62, 4687, 252109, 863, 28730, 3208, 252109, 7468, 370, 14873] ...`
- tokens: `['▁Tuan', 'ꞌ', '▁nꞌ', 'an', '▁na', '▁Con', 'ꞌ', 'a', '▁ts', 'ꞌ', 'ian', '▁T', 'yu', 'as', 'nda', 'ꞌ', '▁ñ', 'ja', 'ꞌ', 'na', 'ꞌ', '▁nji', '▁na', '▁Cot', 'yi', 'ñ', 'om', 'ꞌ', '▁nꞌ', 'an', '▁na', 'qui', 'ꞌ', '▁ts', 'jom', '▁nna', 'ꞌ', 'xu', 'ane', '▁cui'] ...`
- decoded: `Tuanꞌ nꞌan na Conꞌa tsꞌian Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌan naquiꞌ tsjom nnaꞌxuane cui Tuanꞌ …`

**ByT5 (pure byte-level)** — 141 tokens, round-trip ✅
- ids: `[87, 120, 100, 229, 132, 194, 237, 161, 143, 35, 113, 237, 161, 143, 100, 229, 132, 194, 35, 113, 100, 35, 70, 114, 113, 237, 161, 143, 100, 35, 119, 118, 237, 161, 143, 108, 100, 229, 132, 194] ...`
- tokens: `['T', 'u', 'a', 'â', '\x81', '¿', 'ê', '\x9e', '\x8c', ' ', 'n', 'ê', '\x9e', '\x8c', 'a', 'â', '\x81', '¿', ' ', 'n', 'a', ' ', 'C', 'o', 'n', 'ê', '\x9e', '\x8c', 'a', ' ', 't', 's', 'ê', '\x9e', '\x8c', 'i', 'a', 'â', '\x81', '¿'] ...`
- decoded: `Tuaⁿꞌ nꞌaⁿ na Conꞌa tsꞌiaⁿ Tyuasndaꞌ ñjaꞌnaꞌ nji na Cotyiñomꞌ nꞌaⁿ naquiꞌ tsjom nnaꞌxuaⁿe cui Tuaⁿꞌ …`

---
### azg — Jnꞌoon

**Source text (first 100 chars):**
> NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…

**Tachiwin (ours)** — 59 tokens, round-trip ✅
- ids: `[327, 25888, 1923, 1544, 31015, 1018, 11411, 334, 26850, 577, 1018, 333, 323, 7202, 1018, 324, 9062, 577, 1018, 317, 4764, 1018, 323, 7202, 1018, 7519, 12336, 31015, 327, 1022, 323, 1725, 314, 13810, 1241, 8720, 1022, 324, 323, 8720] ...`
- tokens: `['N', 'YO', 'âĢĻĠ', 'Ãĳ', 'Ãĸ', 'ĠN', 'ANK', 'U', 'ANO', 'âĢĻ', 'ĠN', 'T', 'J', 'ÃĵN', 'ĠN', 'K', 'UE', 'âĢĻ', 'ĠN', 'D', 'Ãĵ', 'ĠN', 'J', 'ÃĵN', 'ĠN', 'AK', 'INT', 'Ãĸ', 'N', 'ĠT', 'J', 'AN', 'A', 'âĢĻN', 'ĠJ', 'Ãļ', 'ĠT', 'K', 'J', 'Ãļ'] ...`
- decoded: `NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…`

**GPT-2** — 73 tokens, round-trip ✅
- ids: `[12805, 46, 447, 247, 6184, 239, 127, 244, 399, 15154, 52, 1565, 46, 447, 247, 24563, 41, 127, 241, 45, 46465, 8924, 447, 247, 25524, 127, 241, 18732, 127, 241, 45, 399, 10206, 12394, 127, 244, 45, 41852, 31574, 447] ...`
- tokens: `['NY', 'O', 'âĢ', 'Ļ', 'ĠÃ', 'ĳ', 'Ã', 'ĸ', 'ĠN', 'ANK', 'U', 'AN', 'O', 'âĢ', 'Ļ', 'ĠNT', 'J', 'Ã', 'ĵ', 'N', 'ĠNK', 'UE', 'âĢ', 'Ļ', 'ĠND', 'Ã', 'ĵ', 'ĠNJ', 'Ã', 'ĵ', 'N', 'ĠN', 'AK', 'INT', 'Ã', 'ĸ', 'N', 'ĠTJ', 'ANA', 'âĢ'] ...`
- decoded: `NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 54 tokens, round-trip ✅
- ids: `[23923, 46, 529, 1717, 239, 64461, 452, 16395, 52, 55994, 529, 18125, 41, 52869, 71163, 2279, 529, 39544, 40162, 27816, 52869, 452, 12173, 3301, 64461, 45, 74057, 39874, 529, 45, 622, 71594, 45399, 41, 71594, 21317, 529, 27816, 71594, 75795] ...`
- tokens: `['NY', 'O', '’', ' �', '�', 'Ö', ' N', 'ANK', 'U', 'ANO', '’', ' NT', 'J', 'ÓN', ' NK', 'UE', '’', ' ND', 'Ó', ' NJ', 'ÓN', ' N', 'AK', 'INT', 'Ö', 'N', ' TJ', 'ANA', '’', 'N', ' J', 'Ú', ' TK', 'J', 'Ú', ' NA', '’', ' NJ', 'Ú', ' VIR'] ...`
- decoded: `NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…`

**GPT-4o / GPT-5.x (o200k_base)** — 52 tokens, round-trip ✅
- ids: `[24202, 46, 438, 96432, 9146, 478, 25500, 52, 63114, 438, 31980, 41, 30724, 84243, 3827, 438, 60390, 11818, 35643, 30724, 478, 14587, 7154, 9146, 45, 104320, 32301, 438, 45, 643, 20136, 88984, 41, 20136, 24259, 438, 35643, 20136, 146175, 3042] ...`
- tokens: `['NY', 'O', '’', ' Ñ', 'Ö', ' N', 'ANK', 'U', 'ANO', '’', ' NT', 'J', 'ÓN', ' NK', 'UE', '’', ' ND', 'Ó', ' NJ', 'ÓN', ' N', 'AK', 'INT', 'Ö', 'N', ' TJ', 'ANA', '’', 'N', ' J', 'Ú', ' TK', 'J', 'Ú', ' NA', '’', ' NJ', 'Ú', ' VIR', 'US'] ...`
- decoded: `NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…`

**Gemma 4** — 53 tokens, round-trip ✅
- ids: `[23551, 236806, 236858, 211499, 238255, 646, 22608, 236836, 47194, 236858, 24505, 236863, 34643, 46314, 4708, 236858, 36437, 238870, 31566, 34643, 646, 9978, 7253, 238255, 236797, 88129, 31378, 236858, 236797, 730, 239403, 63814, 236863, 239403, 19674, 236858, 31566, 239403, 119143, 3118] ...`
- tokens: `['NY', 'O', '’', '▁Ñ', 'Ö', '▁N', 'ANK', 'U', 'ANO', '’', '▁NT', 'J', 'ÓN', '▁NK', 'UE', '’', '▁ND', 'Ó', '▁NJ', 'ÓN', '▁N', 'AK', 'INT', 'Ö', 'N', '▁TJ', 'ANA', '’', 'N', '▁J', 'Ú', '▁TK', 'J', 'Ú', '▁NA', '’', '▁NJ', 'Ú', '▁VIR', 'US'] ...`
- decoded: `NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…`

**Meta Muse Glimmer** — 52 tokens, round-trip ✅
- ids: `[34729, 59, 524, 109721, 11399, 448, 30040, 44896, 59, 524, 34597, 54, 27444, 57071, 4021, 524, 52768, 15150, 44488, 27444, 448, 12600, 7358, 11399, 58, 85007, 40476, 524, 58, 605, 28652, 71603, 54, 28652, 24226, 524, 44488, 28652, 169282, 2564] ...`
- tokens: `['NY', 'O', 'âĢĻ', 'ĠÃĳ', 'Ãĸ', 'ĠN', 'ANK', 'UAN', 'O', 'âĢĻ', 'ĠNT', 'J', 'ÃĵN', 'ĠNK', 'UE', 'âĢĻ', 'ĠND', 'Ãĵ', 'ĠNJ', 'ÃĵN', 'ĠN', 'AK', 'INT', 'Ãĸ', 'N', 'ĠTJ', 'ANA', 'âĢĻ', 'N', 'ĠJ', 'Ãļ', 'ĠTK', 'J', 'Ãļ', 'ĠNA', 'âĢĻ', 'ĠNJ', 'Ãļ', 'ĠVIR', 'US'] ...`
- decoded: `NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…`

**Mistral Large 3** — 50 tokens, round-trip ❌
- ids: `[1078, 45370, 1209, 1214, 3251, 41360, 1085, 5010, 39182, 1074, 1211, 35756, 1075, 1085, 20378, 1211, 1078, 1074, 1211, 1078, 3251, 1075, 18320, 1214, 15913, 71794, 3251, 1078, 1074, 1218, 105765, 1074, 1218, 3251, 1078, 1074, 1218, 1086, 9474, 125878] ...`
- tokens: `['N', 'YO', 'Ñ', 'Ö', 'NA', 'NK', 'U', 'AN', 'ONT', 'J', 'Ó', 'NN', 'K', 'U', 'END', 'Ó', 'N', 'J', 'Ó', 'N', 'NA', 'K', 'INT', 'Ö', 'NT', 'JA', 'NA', 'N', 'J', 'Ú', 'TK', 'J', 'Ú', 'NA', 'N', 'J', 'Ú', 'V', 'IR', 'USS'] ...`
- decoded: `NYOÑÖNANKUANONTJÓNNKUENDÓNJÓNNAKINTÖNTJANANJÚTKJÚNANJÚVIRUSSARS-COV-2e.Ninkián`

**Qwen3.8** — 53 tokens, round-trip ✅
- ids: `[22336, 46, 515, 1624, 239, 61222, 443, 15540, 52, 53049, 515, 17132, 41, 50025, 67691, 2158, 515, 37168, 37769, 25865, 50025, 443, 11568, 3118, 61222, 45, 70476, 37492, 515, 45, 604, 68113, 42828, 41, 68113, 20036, 515, 25865, 68113, 72154] ...`
- tokens: `['NY', 'O', 'âĢĻ', 'ĠÃ', 'ĳ', 'Ãĸ', 'ĠN', 'ANK', 'U', 'ANO', 'âĢĻ', 'ĠNT', 'J', 'ÃĵN', 'ĠNK', 'UE', 'âĢĻ', 'ĠND', 'Ãĵ', 'ĠNJ', 'ÃĵN', 'ĠN', 'AK', 'INT', 'Ãĸ', 'N', 'ĠTJ', 'ANA', 'âĢĻ', 'N', 'ĠJ', 'Ãļ', 'ĠTK', 'J', 'Ãļ', 'ĠNA', 'âĢĻ', 'ĠNJ', 'Ãļ', 'ĠVIR'] ...`
- decoded: `NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…`

**DeepSeek-V4-Flash** — 54 tokens, round-trip ✅
- ids: `[33048, 49, 442, 1067, 242, 25070, 471, 38310, 55, 99149, 442, 37348, 44, 55701, 53382, 11698, 442, 46135, 30810, 33302, 55701, 471, 20390, 15918, 25070, 48, 69922, 52211, 442, 48, 552, 61767, 91059, 44, 61767, 23392, 442, 33302, 61767, 721] ...`
- tokens: `['NY', 'O', 'âĢĻ', 'ĠÃ', 'ĳ', 'Ãĸ', 'ĠN', 'ANK', 'U', 'ANO', 'âĢĻ', 'ĠNT', 'J', 'ÃĵN', 'ĠNK', 'UE', 'âĢĻ', 'ĠND', 'Ãĵ', 'ĠNJ', 'ÃĵN', 'ĠN', 'AK', 'INT', 'Ãĸ', 'N', 'ĠTJ', 'ANA', 'âĢĻ', 'N', 'ĠJ', 'Ãļ', 'ĠTK', 'J', 'Ãļ', 'ĠNA', 'âĢĻ', 'ĠNJ', 'Ãļ', 'ĠV'] ...`
- decoded: `NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…`

**GLM-5.2** — 54 tokens, round-trip ✅
- ids: `[22992, 46, 527, 1683, 239, 62911, 451, 15999, 52, 54527, 527, 17633, 41, 51429, 69541, 2230, 527, 38237, 38852, 26632, 51429, 451, 11901, 3221, 62911, 45, 72395, 38566, 527, 45, 619, 69969, 44042, 41, 69969, 20619, 527, 26632, 69969, 74109] ...`
- tokens: `['NY', 'O', 'âĢĻ', 'ĠÃ', 'ĳ', 'Ãĸ', 'ĠN', 'ANK', 'U', 'ANO', 'âĢĻ', 'ĠNT', 'J', 'ÃĵN', 'ĠNK', 'UE', 'âĢĻ', 'ĠND', 'Ãĵ', 'ĠNJ', 'ÃĵN', 'ĠN', 'AK', 'INT', 'Ãĸ', 'N', 'ĠTJ', 'ANA', 'âĢĻ', 'N', 'ĠJ', 'Ãļ', 'ĠTK', 'J', 'Ãļ', 'ĠNA', 'âĢĻ', 'ĠNJ', 'Ãļ', 'ĠVIR'] ...`
- decoded: `NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…`

**Kimi K2.6** — 56 tokens, round-trip ✅
- ids: `[35541, 46, 553, 3648, 239, 88228, 575, 26643, 52, 113058, 553, 31703, 41, 127924, 45, 111995, 3887, 553, 57958, 127924, 39489, 127924, 45, 575, 15958, 4446, 88228, 45, 82336, 59078, 553, 45, 901, 114739, 94154, 41, 114739, 33072, 553, 39489] ...`
- tokens: `['NY', 'O', 'âĢĻ', 'ĠÃ', 'ĳ', 'Ãĸ', 'ĠN', 'ANK', 'U', 'ANO', 'âĢĻ', 'ĠNT', 'J', 'Ãĵ', 'N', 'ĠNK', 'UE', 'âĢĻ', 'ĠND', 'Ãĵ', 'ĠNJ', 'Ãĵ', 'N', 'ĠN', 'AK', 'INT', 'Ãĸ', 'N', 'ĠTJ', 'ANA', 'âĢĻ', 'N', 'ĠJ', 'Ãļ', 'ĠTK', 'J', 'Ãļ', 'ĠNA', 'âĢĻ', 'ĠNJ'] ...`
- decoded: `NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…`

**NLLB-200** — 57 tokens, round-trip ❌
- ids: `[84, 58863, 3, 10848, 249883, 84, 3464, 142072, 126171, 3, 94204, 248194, 179973, 139481, 8749, 3, 108218, 250019, 84, 248194, 179973, 21190, 248152, 184844, 249883, 248098, 109, 248194, 44092, 3, 248098, 156, 250039, 109, 248152, 248194, 250039, 21190, 3, 84] ...`
- tokens: `['▁N', 'YO', '<unk>', '▁Ñ', 'Ö', '▁N', 'AN', 'KU', 'ANO', '<unk>', '▁NT', 'J', 'ÓN', '▁NK', 'UE', '<unk>', '▁ND', 'Ó', '▁N', 'J', 'ÓN', '▁NA', 'K', 'INT', 'Ö', 'N', '▁T', 'J', 'ANA', '<unk>', 'N', '▁J', 'Ú', '▁T', 'K', 'J', 'Ú', '▁NA', '<unk>', '▁N'] ...`
- decoded: `NYO<unk> ÑÖ NANKUANO<unk> NTJÓN NKUE<unk> NDÓ NJÓN NAKINTÖN TJANA<unk>N JÚ TKJÚ NA<unk> NJÚ VIRUS SA…`

**ByT5 (pure byte-level)** — 123 tokens, round-trip ✅
- ids: `[81, 92, 82, 229, 131, 156, 35, 198, 148, 198, 153, 35, 81, 68, 81, 78, 88, 68, 81, 82, 229, 131, 156, 35, 81, 87, 77, 198, 150, 81, 35, 81, 78, 88, 72, 229, 131, 156, 35, 81] ...`
- tokens: `['N', 'Y', 'O', 'â', '\x80', '\x99', ' ', 'Ã', '\x91', 'Ã', '\x96', ' ', 'N', 'A', 'N', 'K', 'U', 'A', 'N', 'O', 'â', '\x80', '\x99', ' ', 'N', 'T', 'J', 'Ã', '\x93', 'N', ' ', 'N', 'K', 'U', 'E', 'â', '\x80', '\x99', ' ', 'N'] ...`
- decoded: `NYO’ ÑÖ NANKUANO’ NTJÓN NKUE’ NDÓ NJÓN NAKINTÖN TJANA’N JÚ TKJÚ NA’ NJÚ VIRUS SARS-COV-2 e. Ninkiá n…`

---
### ctp — Chaꞌtñan

**Source text (first 100 chars):**
> Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…

**Tachiwin (ours)** — 33 tokens, round-trip ✅
- ids: `[327, 5995, 7793, 50197, 611, 4650, 21089, 5864, 644, 1408, 787, 15111, 1839, 696, 1192, 795, 2449, 959, 22936, 737, 21577, 3262, 746, 5436, 62909, 1195, 41031, 5438, 355, 3937, 15111, 1256, 1506]`
- tokens: `['N', 'uĠng', 'atyiĠ', 'Nda', 'aĠn', 'yat', 'Ã«Ġts', 'a,Ġj', 'aĠt', 'aty', 'aĠs', 'Ã«âĢĻ', 'Ã«Ġn', 'ts', 'uâĢĻ', 'uĠn', 'uĠnd', 'oâĢĻ', 'kuent', 'aĠj', 'Ã¯âĢĻÃ¯', 'Ġki', 'aâĢĻ', 'aĠki', 'ekuĠ', 'sh', 'iĠtak', 'ana,Ġ', 'j', 'aĠnu', 'Ã«âĢĻ', 'Ġng', 'âĢ¦']`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…`

**GPT-2** — 63 tokens, round-trip ✅
- ids: `[45, 84, 23370, 265, 48111, 399, 6814, 64, 299, 88, 265, 26689, 256, 11400, 11, 45091, 256, 265, 3972, 264, 26689, 447, 247, 26689, 299, 912, 84, 447, 247, 84, 14364, 299, 4598, 447, 247, 23063, 29188, 474, 26884, 447] ...`
- tokens: `['N', 'u', 'Ġng', 'at', 'yi', 'ĠN', 'da', 'a', 'Ġn', 'y', 'at', 'Ã«', 'Ġt', 'sa', ',', 'Ġja', 'Ġt', 'at', 'ya', 'Ġs', 'Ã«', 'âĢ', 'Ļ', 'Ã«', 'Ġn', 'ts', 'u', 'âĢ', 'Ļ', 'u', 'Ġnu', 'Ġn', 'do', 'âĢ', 'Ļ', 'ku', 'enta', 'Ġj', 'Ã¯', 'âĢ'] ...`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 52 tokens, round-trip ✅
- ids: `[61435, 7933, 266, 39172, 452, 3315, 64, 19541, 266, 12456, 259, 9258, 11, 12203, 72813, 7911, 274, 12456, 529, 12456, 308, 2641, 84, 529, 84, 11148, 15953, 78, 529, 74, 39452, 503, 38672, 529, 38672, 597, 689, 40753, 597, 648] ...`
- tokens: `['Nu', ' ng', 'at', 'yi', ' N', 'da', 'a', ' ny', 'at', 'ë', ' t', 'sa', ',', ' ja', ' tat', 'ya', ' s', 'ë', '’', 'ë', ' n', 'ts', 'u', '’', 'u', ' nu', ' nd', 'o', '’', 'k', 'uenta', ' j', 'ï', '’', 'ï', ' k', 'ia', '’a', ' k', 'ie'] ...`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…`

**GPT-4o / GPT-5.x (o200k_base)** — 42 tokens, round-trip ✅
- ids: `[36273, 1657, 266, 10246, 478, 90964, 4423, 100848, 16992, 11, 3165, 15495, 2090, 54613, 438, 1730, 38583, 84, 34085, 4120, 131559, 438, 4159, 6483, 441, 9954, 438, 9954, 50297, 11401, 36301, 4159, 37671, 2188, 1480, 11, 3165, 4120, 1730, 438] ...`
- tokens: `['Nu', ' ng', 'at', 'yi', ' N', 'daa', ' ny', 'atë', ' tsa', ',', ' ja', ' tat', 'ya', ' së', '’', 'ë', ' nts', 'u', '’u', ' nu', ' ndo', '’', 'ku', 'enta', ' j', 'ï', '’', 'ï', ' kia', '’a', ' kie', 'ku', ' shi', ' tak', 'ana', ',', ' ja', ' nu', 'ë', '’'] ...`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…`

**Gemma 4** — 47 tokens, round-trip ✅
- ids: `[43868, 3375, 18499, 236747, 646, 189920, 11353, 502, 237542, 168531, 236764, 4828, 33325, 2373, 116973, 236858, 237542, 538, 1412, 236756, 236858, 236756, 6713, 19783, 236748, 236858, 4581, 8769, 673, 238527, 236858, 238527, 65892, 236858, 236746, 102380, 4581, 58781, 2660, 1925] ...`
- tokens: `['Nu', '▁ng', 'aty', 'i', '▁N', 'daa', '▁ny', 'at', 'ë', '▁tsa', ',', '▁ja', '▁tat', 'ya', '▁së', '’', 'ë', '▁n', 'ts', 'u', '’', 'u', '▁nu', '▁nd', 'o', '’', 'ku', 'enta', '▁j', 'ï', '’', 'ï', '▁kia', '’', 'a', '▁kie', 'ku', '▁shi', '▁tak', 'ana'] ...`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[40246, 1306, 265, 16541, 448, 2382, 77, 8956, 64581, 78963, 24, 4088, 48439, 3780, 35348, 524, 1207, 134077, 97, 56994, 3884, 307, 2128, 524, 3564, 6821, 493, 14323, 524, 14323, 40704, 14258, 72296, 3564, 98390, 2399, 2089, 24, 4088, 3884] ...`
- tokens: `['Nu', 'Ġng', 'at', 'yi', 'ĠN', 'da', 'a', 'Ġny', 'atÃ«', 'Ġtsa', ',', 'Ġja', 'Ġtat', 'ya', 'ĠsÃ«', 'âĢĻ', 'Ã«', 'Ġnts', 'u', 'âĢĻu', 'Ġnu', 'Ġn', 'do', 'âĢĻ', 'ku', 'enta', 'Ġj', 'Ã¯', 'âĢĻ', 'Ã¯', 'Ġkia', 'âĢĻa', 'Ġkie', 'ku', 'Ġshi', 'Ġtak', 'ana', ',', 'Ġja', 'Ġnu'] ...`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…`

**Mistral Large 3** — 38 tokens, round-trip ❌
- ids: `[1078, 1851, 1269, 15958, 1078, 3190, 2653, 1269, 1235, 2392, 1097, 22916, 1269, 39433, 1288, 1235, 1235, 1684, 6453, 1384, 2042, 1662, 11994, 2146, 1239, 1239, 111574, 1489, 13320, 3506, 1276, 1489, 3088, 1044, 12742, 1117, 1235, 1716]`
- tokens: `['N', 'ung', 'at', 'yi', 'N', 'da', 'any', 'at', 'ë', 'ts', 'a', ',j', 'at', 'aty', 'as', 'ë', 'ë', 'nt', 'su', 'un', 'und', 'ok', 'uent', 'aj', 'ï', 'ï', 'kia', 'ak', 'iek', 'ush', 'it', 'ak', 'ana', ',', 'jan', 'u', 'ë', 'ng']`
- decoded: `NungatyiNdaanyatëtsa,jatatyasëëntsuunundokuentajïïkiaakiekushitakana,januëng`

**Qwen3.8** — 49 tokens, round-trip ✅
- ids: `[58300, 7531, 266, 36814, 443, 3131, 64, 18431, 266, 11831, 259, 8808, 11, 11598, 69276, 7509, 191995, 515, 11831, 307, 2491, 84, 515, 84, 10589, 15124, 78, 515, 74, 37080, 492, 36328, 515, 36328, 172657, 38341, 163697, 11788, 542, 72] ...`
- tokens: `['Nu', 'Ġng', 'at', 'yi', 'ĠN', 'da', 'a', 'Ġny', 'at', 'Ã«', 'Ġt', 'sa', ',', 'Ġja', 'Ġtat', 'ya', 'ĠsÃ«', 'âĢĻ', 'Ã«', 'Ġn', 'ts', 'u', 'âĢĻ', 'u', 'Ġnu', 'Ġnd', 'o', 'âĢĻ', 'k', 'uenta', 'Ġj', 'Ã¯', 'âĢĻ', 'Ã¯', 'Ġkia', 'âĢĻa', 'Ġkie', 'ku', 'Ġsh', 'i'] ...`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…`

**DeepSeek-V4-Flash** — 52 tokens, round-trip ✅
- ids: `[79203, 16819, 28027, 75, 471, 4623, 67, 13777, 268, 11241, 259, 12872, 14, 9739, 94144, 4789, 269, 11241, 442, 11241, 313, 1648, 87, 442, 87, 12949, 39350, 81, 442, 6648, 13684, 597, 16709, 442, 16709, 473, 601, 442, 67, 124680] ...`
- tokens: `['Nu', 'Ġng', 'aty', 'i', 'ĠN', 'da', 'a', 'Ġny', 'at', 'Ã«', 'Ġt', 'sa', ',', 'Ġja', 'Ġtat', 'ya', 'Ġs', 'Ã«', 'âĢĻ', 'Ã«', 'Ġn', 'ts', 'u', 'âĢĻ', 'u', 'Ġnu', 'Ġnd', 'o', 'âĢĻ', 'ku', 'enta', 'Ġj', 'Ã¯', 'âĢĻ', 'Ã¯', 'Ġk', 'ia', 'âĢĻ', 'a', 'Ġkie'] ...`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…`

**GLM-5.2** — 50 tokens, round-trip ✅
- ids: `[59915, 7777, 266, 37873, 451, 3235, 64, 18969, 266, 12173, 259, 9078, 11, 11931, 71167, 7755, 274, 12173, 527, 12173, 308, 2576, 84, 527, 84, 10903, 15569, 78, 527, 74, 38145, 502, 37377, 527, 37377, 144700, 39438, 144338, 12127, 557] ...`
- tokens: `['Nu', 'Ġng', 'at', 'yi', 'ĠN', 'da', 'a', 'Ġny', 'at', 'Ã«', 'Ġt', 'sa', ',', 'Ġja', 'Ġtat', 'ya', 'Ġs', 'Ã«', 'âĢĻ', 'Ã«', 'Ġn', 'ts', 'u', 'âĢĻ', 'u', 'Ġnu', 'Ġnd', 'o', 'âĢĻ', 'k', 'uenta', 'Ġj', 'Ã¯', 'âĢĻ', 'Ã¯', 'Ġkia', 'âĢĻa', 'Ġkie', 'ku', 'Ġsh'] ...`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…`

**Kimi K2.6** — 49 tokens, round-trip ✅
- ids: `[73794, 14816, 266, 43483, 575, 147566, 22547, 266, 7863, 258, 12140, 11, 17001, 36753, 8903, 163212, 553, 7863, 326, 1891, 84, 553, 84, 25181, 19997, 78, 553, 15759, 44617, 712, 44187, 553, 44187, 718, 985, 161537, 718, 1010, 15759, 149852] ...`
- tokens: `['Nu', 'Ġng', 'at', 'yi', 'ĠN', 'daa', 'Ġny', 'at', 'Ã«', 'Ġt', 'sa', ',', 'Ġja', 'Ġtat', 'ya', 'ĠsÃ«', 'âĢĻ', 'Ã«', 'Ġn', 'ts', 'u', 'âĢĻ', 'u', 'Ġnu', 'Ġnd', 'o', 'âĢĻ', 'ku', 'enta', 'Ġj', 'Ã¯', 'âĢĻ', 'Ã¯', 'Ġk', 'ia', 'âĢĻa', 'Ġk', 'ie', 'ku', 'Ġshi'] ...`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…`

**NLLB-200** — 42 tokens, round-trip ❌
- ids: `[3615, 78692, 486, 8051, 248060, 318, 22278, 2499, 248079, 423, 2832, 115, 11037, 3, 248170, 7734, 248068, 3, 248068, 713, 7710, 3, 203, 2329, 61, 248654, 3, 248654, 2711, 3, 248060, 337, 3269, 2956, 199182, 248079, 423, 713, 248170, 3] ...`
- tokens: `['▁Nu', '▁ngat', 'yi', '▁Nda', 'a', '▁ny', 'atë', '▁tsa', ',', '▁ja', '▁tat', 'ya', '▁së', '<unk>', 'ë', '▁nts', 'u', '<unk>', 'u', '▁nu', '▁ndo', '<unk>', 'ku', 'enta', '▁j', 'ï', '<unk>', 'ï', '▁kia', '<unk>', 'a', '▁ki', 'eku', '▁shi', '▁takana', ',', '▁ja', '▁nu', 'ë', '<unk>'] ...`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së<unk>ë ntsu<unk>u nu ndo<unk>kuenta jï<unk>ï kia<unk>a kieku sh…`

**ByT5 (pure byte-level)** — 121 tokens, round-trip ✅
- ids: `[81, 120, 35, 113, 106, 100, 119, 124, 108, 35, 81, 103, 100, 100, 35, 113, 124, 100, 119, 198, 174, 35, 119, 118, 100, 47, 35, 109, 100, 35, 119, 100, 119, 124, 100, 35, 118, 198, 174, 229] ...`
- tokens: `['N', 'u', ' ', 'n', 'g', 'a', 't', 'y', 'i', ' ', 'N', 'd', 'a', 'a', ' ', 'n', 'y', 'a', 't', 'Ã', '«', ' ', 't', 's', 'a', ',', ' ', 'j', 'a', ' ', 't', 'a', 't', 'y', 'a', ' ', 's', 'Ã', '«', 'â'] ...`
- decoded: `Nu ngatyi Ndaa nyatë tsa, ja tatya së’ë ntsu’u nu ndo’kuenta jï’ï kia’a kieku shi takana, ja nuë’ ng…`

---
### cya — Chaꞌtñan

**Source text (first 100 chars):**
> Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…

**Tachiwin (ours)** — 24 tokens, round-trip ✅
- ids: `[1173, 10946, 60668, 2098, 9889, 16054, 680, 17301, 10758, 1688, 58483, 2519, 827, 48241, 19807, 983, 13882, 15884, 604, 8437, 1128, 370, 13051, 1506]`
- tokens: `['Qu', 'ichenĠ', 'Chijy', "a'Ġn", "tsu'hu", 'iĠsu', 'unĠ', "'inĠn", 'aĠnch', 'ga', 'aĠxa', 'aĠty', "i'", 'inĠtyaaĠn', "aĠcha'", 'ĠÃ±', "a'anĠn", "tsu'huiĠcha'", 'Ġs', "u'hu", 'aĠl', 'y', 'iya', 'âĢ¦']`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

**GPT-2** — 51 tokens, round-trip ✅
- ids: `[4507, 41437, 609, 2926, 3972, 6, 299, 912, 84, 6, 71, 9019, 424, 403, 705, 259, 12385, 299, 354, 4908, 64, 2124, 7252, 1259, 72, 6, 259, 1259, 7252, 12385, 17792, 6, 6184, 109, 64, 6, 272, 299, 912, 84] ...`
- tokens: `['Qu', 'ichen', 'ĠCh', 'ij', 'ya', "'", 'Ġn', 'ts', 'u', "'", 'h', 'ui', 'Ġsu', 'un', "Ġ'", 'in', 'Ġna', 'Ġn', 'ch', 'ga', 'a', 'Ġx', 'aa', 'Ġty', 'i', "'", 'in', 'Ġty', 'aa', 'Ġna', 'Ġcha', "'", 'ĠÃ', '±', 'a', "'", 'an', 'Ġn', 'ts', 'u'] ...`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 44 tokens, round-trip ✅
- ids: `[2232, 29424, 921, 3251, 7911, 6, 308, 2641, 84, 88253, 924, 359, 364, 258, 4415, 308, 67040, 5418, 865, 5418, 13892, 72, 52152, 13892, 5418, 4415, 13826, 6, 1717, 109, 64, 62595, 308, 2641, 84, 88253, 13826, 6, 924, 39982] ...`
- tokens: `['Qu', 'ichen', ' Ch', 'ij', 'ya', "'", ' n', 'ts', 'u', "'hui", ' su', 'un', " '", 'in', ' na', ' n', 'chg', 'aa', ' x', 'aa', ' ty', 'i', "'in", ' ty', 'aa', ' na', ' cha', "'", ' �', '�', 'a', "'an", ' n', 'ts', 'u', "'hui", ' cha', "'", ' su', "'h"] ...`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

**GPT-4o / GPT-5.x (o200k_base)** — 41 tokens, round-trip ✅
- ids: `[2231, 14327, 1036, 681, 2090, 6, 38583, 84, 43820, 593, 373, 461, 258, 898, 45428, 153328, 1215, 3545, 260, 10246, 17942, 260, 14372, 898, 7884, 6, 47973, 64, 37751, 38583, 84, 43820, 7884, 6, 593, 10612, 2425, 305, 10246, 2090] ...`
- tokens: `['Qu', 'ichen', ' Ch', 'ij', 'ya', "'", ' nts', 'u', "'hui", ' su', 'un', " '", 'in', ' na', ' nch', 'gaa', ' x', 'aa', ' t', 'yi', "'in", ' t', 'yaa', ' na', ' cha', "'", ' ñ', 'a', "'an", ' nts', 'u', "'hui", ' cha', "'", ' su', "'h", 'ua', ' l', 'yi', 'ya'] ...`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

**Gemma 4** — 48 tokens, round-trip ✅
- ids: `[3285, 15893, 971, 1636, 2373, 236789, 538, 1412, 236756, 236789, 25747, 664, 602, 756, 495, 1784, 538, 574, 2169, 236746, 1123, 9236, 11832, 236747, 236789, 495, 494, 231118, 1784, 8700, 236789, 236743, 10560, 236789, 508, 538, 1412, 236756, 236789, 25747] ...`
- tokens: `['Qu', 'ichen', '▁Ch', 'ij', 'ya', "'", '▁n', 'ts', 'u', "'", 'hui', '▁su', 'un', "▁'", 'in', '▁na', '▁n', 'ch', 'ga', 'a', '▁x', 'aa', '▁ty', 'i', "'", 'in', '▁t', 'yaa', '▁na', '▁cha', "'", '▁', 'ña', "'", 'an', '▁n', 'ts', 'u', "'", 'hui'] ...`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

**Meta Muse Glimmer** — 43 tokens, round-trip ✅
- ids: `[1120, 25548, 961, 1170, 3780, 19, 134077, 97, 58130, 819, 309, 481, 259, 1181, 307, 334, 3041, 77, 831, 6194, 9689, 85, 14118, 260, 3780, 77, 1181, 11192, 19, 131440, 77, 55699, 134077, 97, 58130, 11192, 19, 819, 17484, 2563] ...`
- tokens: `['Qu', 'ichen', 'ĠCh', 'ij', 'ya', "'", 'Ġnts', 'u', "'hui", 'Ġsu', 'un', "Ġ'", 'in', 'Ġna', 'Ġn', 'ch', 'ga', 'a', 'Ġx', 'aa', 'Ġty', 'i', "'in", 'Ġt', 'ya', 'a', 'Ġna', 'Ġcha', "'", 'ĠÃ±', 'a', "'an", 'Ġnts', 'u', "'hui", 'Ġcha', "'", 'Ġsu', "'h", 'ua'] ...`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

**Mistral Large 3** — 38 tokens, round-trip ❌
- ids: `[6605, 22724, 2814, 2043, 4263, 1039, 1684, 6453, 6782, 11015, 1117, 1384, 1039, 4377, 53112, 3577, 2753, 13317, 15958, 17831, 4263, 1271, 34495, 1039, 1241, 1097, 1039, 19107, 6453, 6782, 1117, 36252, 1681, 1117, 6782, 1830, 15958, 4263]`
- tokens: `['Qu', 'ichen', 'Ch', 'ij', 'ya', "'", 'nt', 'su', "'h", 'uis', 'u', 'un', "'", 'inn', 'anch', 'ga', 'ax', 'aat', 'yi', "'int", 'ya', 'an', 'acha', "'", 'ñ', 'a', "'", 'annt', 'su', "'h", 'u', 'icha', "'s", 'u', "'h", 'ual', 'yi', 'ya']`
- decoded: `QuichenChijya'ntsu'huisuun'innanchgaaxaatyi'intyaanacha'ña'anntsu'huicha'su'hualyiya`

**Qwen3.8** — 44 tokens, round-trip ✅
- ids: `[2114, 27404, 882, 3071, 7509, 6, 307, 2491, 84, 84146, 885, 354, 359, 258, 4176, 307, 63714, 5137, 830, 5137, 13187, 72, 49333, 13187, 5137, 4176, 13127, 6, 1624, 109, 64, 59421, 307, 2491, 84, 84146, 13127, 6, 885, 37596] ...`
- tokens: `['Qu', 'ichen', 'ĠCh', 'ij', 'ya', "'", 'Ġn', 'ts', 'u', "'hui", 'Ġsu', 'un', "Ġ'", 'in', 'Ġna', 'Ġn', 'chg', 'aa', 'Ġx', 'aa', 'Ġty', 'i', "'in", 'Ġty', 'aa', 'Ġna', 'Ġcha', "'", 'ĠÃ', '±', 'a', "'an", 'Ġn', 'ts', 'u', "'hui", 'Ġcha', "'", 'Ġsu', "'h"] ...`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[4100, 25838, 899, 2047, 4789, 9, 313, 1648, 87, 93805, 498, 371, 905, 261, 3119, 313, 348, 3100, 67, 1527, 7478, 1574, 75, 35072, 1574, 7478, 3119, 15782, 9, 110007, 67, 47533, 313, 1648, 87, 93805, 15782, 9, 498, 53323] ...`
- tokens: `['Qu', 'ichen', 'ĠCh', 'ij', 'ya', "'", 'Ġn', 'ts', 'u', "'hui", 'Ġsu', 'un', "Ġ'", 'in', 'Ġna', 'Ġn', 'ch', 'ga', 'a', 'Ġx', 'aa', 'Ġty', 'i', "'in", 'Ġty', 'aa', 'Ġna', 'Ġcha', "'", 'ĠÃ±', 'a', "'an", 'Ġn', 'ts', 'u', "'hui", 'Ġcha', "'", 'Ġsu', "'h"] ...`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

**GLM-5.2** — 44 tokens, round-trip ✅
- ids: `[2183, 28226, 910, 3172, 7755, 6, 308, 2576, 84, 86431, 913, 359, 364, 258, 4317, 308, 65460, 5305, 856, 5305, 13571, 72, 50717, 13571, 5305, 4317, 13508, 6, 1683, 109, 64, 61063, 308, 2576, 84, 86431, 13508, 6, 913, 38674] ...`
- tokens: `['Qu', 'ichen', 'ĠCh', 'ij', 'ya', "'", 'Ġn', 'ts', 'u', "'hui", 'Ġsu', 'un', "Ġ'", 'in', 'Ġna', 'Ġn', 'chg', 'aa', 'Ġx', 'aa', 'Ġty', 'i', "'in", 'Ġty', 'aa', 'Ġna', 'Ġcha', "'", 'ĠÃ', '±', 'a', "'an", 'Ġn', 'ts', 'u', "'hui", 'Ġcha', "'", 'Ġsu', "'h"] ...`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

**Kimi K2.6** — 47 tokens, round-trip ✅
- ids: `[3655, 73523, 1368, 3694, 8903, 6, 326, 1891, 84, 29534, 3281, 1054, 445, 542, 259, 7915, 326, 409, 4132, 64, 1288, 7028, 21403, 72, 85519, 21403, 7028, 7915, 28833, 6, 3648, 109, 64, 95772, 326, 1891, 84, 29534, 3281, 28833] ...`
- tokens: `['Qu', 'ichen', 'ĠCh', 'ij', 'ya', "'", 'Ġn', 'ts', 'u', "'h", 'ui', 'Ġsu', 'un', "Ġ'", 'in', 'Ġna', 'Ġn', 'ch', 'ga', 'a', 'Ġx', 'aa', 'Ġty', 'i', "'in", 'Ġty', 'aa', 'Ġna', 'Ġcha', "'", 'ĠÃ', '±', 'a', "'an", 'Ġn', 'ts', 'u', "'h", 'ui', 'Ġcha'] ...`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

**NLLB-200** — 41 tokens, round-trip ❌
- ids: `[20352, 2747, 4973, 73777, 248116, 7734, 248068, 248116, 15510, 40708, 238, 12, 62, 15213, 15564, 171308, 7, 486, 248116, 12, 7, 6161, 62, 1774, 248116, 18195, 248116, 4, 7734, 248068, 248116, 15510, 1774, 248116, 327, 248116, 43804, 55, 486, 115] ...`
- tokens: `['▁Qui', 'chen', '▁Chi', 'jya', "'", '▁nts', 'u', "'", 'hui', '▁suun', "▁'", 'in', '▁na', '▁nch', 'gaa', '▁xaa', '▁t', 'yi', "'", 'in', '▁t', 'yaa', '▁na', '▁cha', "'", '▁ña', "'", 'an', '▁nts', 'u', "'", 'hui', '▁cha', "'", '▁su', "'", 'hua', '▁l', 'yi', 'ya'] ...`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

**ByT5 (pure byte-level)** — 104 tokens, round-trip ✅
- ids: `[84, 120, 108, 102, 107, 104, 113, 35, 70, 107, 108, 109, 124, 100, 42, 35, 113, 119, 118, 120, 42, 107, 120, 108, 35, 118, 120, 120, 113, 35, 42, 108, 113, 35, 113, 100, 35, 113, 102, 107] ...`
- tokens: `['Q', 'u', 'i', 'c', 'h', 'e', 'n', ' ', 'C', 'h', 'i', 'j', 'y', 'a', "'", ' ', 'n', 't', 's', 'u', "'", 'h', 'u', 'i', ' ', 's', 'u', 'u', 'n', ' ', "'", 'i', 'n', ' ', 'n', 'a', ' ', 'n', 'c', 'h'] ...`
- decoded: `Quichen Chijya' ntsu'hui suun 'in na nchgaa xaa tyi'in tyaa na cha' ña'an ntsu'hui cha' su'hua lyiya…`

---
### pei — Chichimeco-Jonaz

**Source text (first 100 chars):**
> Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…

**Tachiwin (ours)** — 32 tokens, round-trip ✅
- ids: `[329, 817, 1172, 4830, 5063, 699, 45499, 616, 3005, 46752, 946, 4231, 1319, 750, 4149, 18973, 3007, 5063, 699, 19822, 12437, 15434, 12512, 4283, 46877, 363, 1836, 801, 36301, 735, 353, 1506]`
- tokens: `['P', 'aĠb', 'eĠk', 'aneĠ', 'mah', 'arĠ', 'urâĢĻuĠ', 'ak', 'hasĠ', 'mund', 'aĠr', 'inh', 'iĠnd', 'iĠt', 'akaĠ', 'utsâĢĻ', 'ahnĠ', 'mah', 'arĠ', 'apâĢĻ', 'inĠp', 'aĠbeĠ', 'urâĢĻ', 'uĠma', 'harĠ', 'r', 'iniĠ', 'aw', 'abĠs', 'ik', 'h', 'âĢ¦']`
- decoded: `Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…`

**GPT-2** — 47 tokens, round-trip ✅
- ids: `[28875, 307, 479, 1531, 285, 37325, 2956, 447, 247, 84, 47594, 10134, 27943, 64, 374, 259, 5303, 299, 10989, 256, 8130, 3384, 82, 447, 247, 15386, 285, 37325, 2471, 447, 247, 259, 14187, 307, 2956, 447, 247, 84, 285, 37325] ...`
- tokens: `['Pa', 'Ġbe', 'Ġk', 'ane', 'Ġm', 'ahar', 'Ġur', 'âĢ', 'Ļ', 'u', 'Ġak', 'has', 'Ġmund', 'a', 'Ġr', 'in', 'hi', 'Ġn', 'di', 'Ġt', 'aka', 'Ġut', 's', 'âĢ', 'Ļ', 'ahn', 'Ġm', 'ahar', 'Ġap', 'âĢ', 'Ļ', 'in', 'Ġpa', 'Ġbe', 'Ġur', 'âĢ', 'Ļ', 'u', 'Ġm', 'ahar'] ...`
- decoded: `Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 41 tokens, round-trip ✅
- ids: `[20908, 387, 597, 2194, 44316, 277, 4433, 529, 84, 17774, 4752, 296, 27990, 54821, 6151, 15953, 72, 259, 13637, 220, 6256, 529, 30660, 44316, 277, 1469, 64623, 7251, 387, 4433, 529, 84, 44316, 277, 436, 6729, 1384, 370, 274, 31603] ...`
- tokens: `['Pa', ' be', ' k', 'ane', ' mah', 'ar', ' ur', '’', 'u', ' ak', 'has', ' m', 'unda', ' rin', 'hi', ' nd', 'i', ' t', 'aka', ' ', 'uts', '’', 'ahn', ' mah', 'ar', ' ap', '’in', ' pa', ' be', ' ur', '’', 'u', ' mah', 'ar', ' r', 'ini', ' aw', 'ab', ' s', 'ikh'] ...`
- decoded: `Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…`

**GPT-4o / GPT-5.x (o200k_base)** — 35 tokens, round-trip ✅
- ids: `[19226, 413, 68747, 831, 8665, 4191, 34085, 2946, 5429, 284, 9683, 24870, 3686, 12798, 55655, 71437, 438, 36378, 831, 8665, 1419, 15276, 2428, 413, 4191, 34085, 831, 8665, 428, 2363, 1579, 378, 265, 18226, 1131]`
- tokens: `['Pa', ' be', ' kane', ' ma', 'har', ' ur', '’u', ' ak', 'has', ' m', 'unda', ' rin', 'hi', ' ndi', ' taka', ' uts', '’', 'ahn', ' ma', 'har', ' ap', '’in', ' pa', ' be', ' ur', '’u', ' ma', 'har', ' r', 'ini', ' aw', 'ab', ' s', 'ikh', '…']`
- decoded: `Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…`

**Gemma 4** — 38 tokens, round-trip ✅
- ids: `[11640, 577, 206771, 16899, 516, 5425, 236858, 236756, 8025, 5594, 520, 12554, 33679, 2202, 110343, 128791, 184126, 236858, 21660, 16899, 516, 3702, 236858, 495, 3306, 577, 5425, 236858, 236756, 16899, 516, 637, 2818, 1764, 596, 503, 18854, 237064]`
- tokens: `['Pa', '▁be', '▁kane', '▁mah', 'ar', '▁ur', '’', 'u', '▁ak', 'has', '▁m', 'unda', '▁rin', 'hi', '▁ndi', '▁taka', '▁uts', '’', 'ahn', '▁mah', 'ar', '▁ap', '’', 'in', '▁pa', '▁be', '▁ur', '’', 'u', '▁mah', 'ar', '▁r', 'ini', '▁aw', 'ab', '▁s', 'ikh', '…']`
- decoded: `Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…`

**Meta Muse Glimmer** — 37 tokens, round-trip ✅
- ids: `[11909, 446, 383, 1820, 17607, 281, 4486, 56994, 6119, 6301, 287, 9829, 380, 4727, 85, 54122, 98230, 121691, 524, 24167, 17607, 281, 765, 11291, 3091, 446, 4486, 56994, 17607, 281, 380, 2529, 2381, 378, 268, 30169, 1456]`
- tokens: `['Pa', 'Ġbe', 'Ġk', 'ane', 'Ġmah', 'ar', 'Ġur', 'âĢĻu', 'Ġak', 'has', 'Ġm', 'unda', 'Ġr', 'inh', 'i', 'Ġndi', 'Ġtaka', 'Ġuts', 'âĢĻ', 'ahn', 'Ġmah', 'ar', 'Ġap', 'âĢĻin', 'Ġpa', 'Ġbe', 'Ġur', 'âĢĻu', 'Ġmah', 'ar', 'Ġr', 'ini', 'Ġaw', 'ab', 'Ġs', 'ikh', 'âĢ¦']`
- decoded: `Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…`

**Mistral Large 3** — 30 tokens, round-trip ❌
- ids: `[1080, 1401, 2166, 1271, 1356, 76645, 20836, 1489, 9006, 23814, 1277, 10022, 1629, 1276, 1489, 123337, 9661, 1109, 76645, 1466, 111451, 5337, 1328, 1403, 1816, 3638, 75939, 1119, 8217, 37532]`
- tokens: `['P', 'ab', 'ek', 'an', 'em', 'ahar', 'uru', 'ak', 'has', 'mund', 'ar', 'inh', 'ind', 'it', 'ak', 'auts', 'ahn', 'm', 'ahar', 'ap', 'inp', 'abe', 'ur', 'um', 'ah', 'arr', 'inia', 'w', 'abs', 'ikh']`
- decoded: `Pabekanemaharuruakhasmundarinhinditakautsahnmaharapinpabeurumaharriniawabsikh`

**Qwen3.8** — 39 tokens, round-trip ✅
- ids: `[19675, 381, 580, 2077, 41790, 277, 4194, 515, 84, 16814, 4497, 295, 26030, 51920, 5834, 15124, 72, 202699, 204138, 515, 28594, 41790, 277, 1391, 61377, 6885, 381, 4194, 515, 84, 41790, 277, 427, 6383, 1312, 365, 274, 29507, 1873]`
- tokens: `['Pa', 'Ġbe', 'Ġk', 'ane', 'Ġmah', 'ar', 'Ġur', 'âĢĻ', 'u', 'Ġak', 'has', 'Ġm', 'unda', 'Ġrin', 'hi', 'Ġnd', 'i', 'Ġtaka', 'Ġuts', 'âĢĻ', 'ahn', 'Ġmah', 'ar', 'Ġap', 'âĢĻin', 'Ġpa', 'Ġbe', 'Ġur', 'âĢĻ', 'u', 'Ġmah', 'ar', 'Ġr', 'ini', 'Ġaw', 'ab', 'Ġs', 'ikh', 'âĢ¦']`
- decoded: `Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…`

**DeepSeek-V4-Flash** — 42 tokens, round-trip ✅
- ids: `[10749, 366, 473, 2561, 44826, 287, 4039, 442, 87, 15667, 12390, 292, 28844, 99467, 6366, 39350, 75, 259, 10118, 3404, 85, 442, 25557, 44826, 287, 3799, 442, 261, 2864, 366, 4039, 442, 87, 44826, 287, 494, 4981, 6326, 425, 269] ...`
- tokens: `['Pa', 'Ġbe', 'Ġk', 'ane', 'Ġmah', 'ar', 'Ġur', 'âĢĻ', 'u', 'Ġak', 'has', 'Ġm', 'unda', 'Ġrin', 'hi', 'Ġnd', 'i', 'Ġt', 'aka', 'Ġut', 's', 'âĢĻ', 'ahn', 'Ġmah', 'ar', 'Ġap', 'âĢĻ', 'in', 'Ġpa', 'Ġbe', 'Ġur', 'âĢĻ', 'u', 'Ġmah', 'ar', 'Ġr', 'ini', 'Ġaw', 'ab', 'Ġs'] ...`
- decoded: `Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…`

**GLM-5.2** — 41 tokens, round-trip ✅
- ids: `[20250, 387, 595, 2145, 42970, 277, 4335, 527, 84, 17303, 4648, 296, 26806, 53364, 6023, 15569, 72, 259, 13326, 220, 6128, 527, 29448, 42970, 277, 1443, 63070, 7106, 387, 4335, 527, 84, 42970, 277, 435, 6591, 1360, 370, 274, 30385] ...`
- tokens: `['Pa', 'Ġbe', 'Ġk', 'ane', 'Ġmah', 'ar', 'Ġur', 'âĢĻ', 'u', 'Ġak', 'has', 'Ġm', 'unda', 'Ġrin', 'hi', 'Ġnd', 'i', 'Ġt', 'aka', 'Ġ', 'uts', 'âĢĻ', 'ahn', 'Ġmah', 'ar', 'Ġap', 'âĢĻin', 'Ġpa', 'Ġbe', 'Ġur', 'âĢĻ', 'u', 'Ġmah', 'ar', 'Ġr', 'ini', 'Ġaw', 'ab', 'Ġs', 'ikh'] ...`
- decoded: `Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…`

**Kimi K2.6** — 42 tokens, round-trip ✅
- ids: `[41432, 413, 718, 3630, 53954, 287, 7293, 553, 84, 26814, 8921, 300, 43949, 159646, 9663, 19997, 72, 258, 16528, 8513, 82, 553, 39464, 53954, 287, 981, 553, 259, 13484, 413, 7293, 553, 84, 53954, 287, 521, 6978, 2067, 424, 278] ...`
- tokens: `['Pa', 'Ġbe', 'Ġk', 'ane', 'Ġmah', 'ar', 'Ġur', 'âĢĻ', 'u', 'Ġak', 'has', 'Ġm', 'unda', 'Ġrin', 'hi', 'Ġnd', 'i', 'Ġt', 'aka', 'Ġut', 's', 'âĢĻ', 'ahn', 'Ġmah', 'ar', 'Ġap', 'âĢĻ', 'in', 'Ġpa', 'Ġbe', 'Ġur', 'âĢĻ', 'u', 'Ġmah', 'ar', 'Ġr', 'ini', 'Ġaw', 'ab', 'Ġs'] ...`
- decoded: `Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…`

**NLLB-200** — 33 tokens, round-trip ❌
- ids: `[1201, 280, 31807, 92323, 1320, 3, 248068, 285, 3775, 69997, 4671, 143, 964, 10288, 23370, 3, 963, 248063, 92323, 538, 3, 12, 308, 280, 1320, 3, 248068, 92323, 97997, 9, 9900, 164054, 284]`
- tokens: `['▁Pa', '▁be', '▁kane', '▁mahar', '▁ur', '<unk>', 'u', '▁ak', 'has', '▁munda', '▁rin', 'hi', '▁ndi', '▁taka', '▁uts', '<unk>', 'ah', 'n', '▁mahar', '▁ap', '<unk>', 'in', '▁pa', '▁be', '▁ur', '<unk>', 'u', '▁mahar', '▁rini', '▁a', 'wab', '▁sikh', '...']`
- decoded: `Pa be kane mahar ur<unk>u akhas munda rinhi ndi taka uts<unk>ahn mahar ap<unk>in pa be ur<unk>u maha…`

**ByT5 (pure byte-level)** — 111 tokens, round-trip ✅
- ids: `[83, 100, 35, 101, 104, 35, 110, 100, 113, 104, 35, 112, 100, 107, 100, 117, 35, 120, 117, 229, 131, 156, 120, 35, 100, 110, 107, 100, 118, 35, 112, 120, 113, 103, 100, 35, 117, 108, 113, 107] ...`
- tokens: `['P', 'a', ' ', 'b', 'e', ' ', 'k', 'a', 'n', 'e', ' ', 'm', 'a', 'h', 'a', 'r', ' ', 'u', 'r', 'â', '\x80', '\x99', 'u', ' ', 'a', 'k', 'h', 'a', 's', ' ', 'm', 'u', 'n', 'd', 'a', ' ', 'r', 'i', 'n', 'h'] ...`
- decoded: `Pa be kane mahar ur’u akhas munda rinhi ndi taka uts’ahn mahar ap’in pa be ur’u mahar rini awab sikh…`

---
### chj — Jmiih kia’ dzä ‘vï ï, Jujmi

**Source text (first 100 chars):**
> Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…

**Tachiwin (ours)** — 50 tokens, round-trip ✅
- ids: `[1467, 49050, 55194, 912, 770, 2563, 2294, 800, 560, 770, 783, 318, 779, 858, 728, 1238, 714, 824, 10478, 555, 568, 1083, 912, 770, 2563, 956, 2563, 2294, 800, 560, 770, 6385, 648, 9907, 568, 20581, 728, 2306, 3934, 2280] ...`
- tokens: `['El', "Ãł'Ġ", "li'Ġ", 'lak', 'Ã¶', 'Ġit', "Ã¤'", 'Ġts', 'ar', 'Ã¶', "'Ġ", 'E', 'ju', "o'", 'Ġw', 'Ã²', 'Ġch', 'Ã¬', 'Ã¬Ġ', 'er', 'el', 'ooĠ', 'lak', 'Ã¶', 'Ġit', 'Ã¯', 'Ġit', "Ã¤'", 'Ġts', 'ar', 'Ã¶', "',Ġ", 'ej', 'Ã¤Ġr', 'el', 'Ã²Ã²', 'Ġw', 'Å¾', 'jÃŃ', 'Ġji'] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

**GPT-2** — 71 tokens, round-trip ✅
- ids: `[9527, 24247, 6, 7649, 6, 300, 461, 9101, 340, 11033, 6, 40379, 283, 9101, 6, 412, 14396, 78, 6, 266, 127, 110, 442, 127, 105, 127, 105, 304, 2411, 2238, 300, 461, 9101, 340, 26884, 340, 11033, 6, 40379, 283] ...`
- tokens: `['El', 'Ãł', "'", 'Ġli', "'", 'Ġl', 'ak', 'Ã¶', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar', 'Ã¶', "'", 'ĠE', 'ju', 'o', "'", 'Ġw', 'Ã', '²', 'Ġch', 'Ã', '¬', 'Ã', '¬', 'Ġe', 'rel', 'oo', 'Ġl', 'ak', 'Ã¶', 'Ġit', 'Ã¯', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar'] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 57 tokens, round-trip ✅
- ids: `[6719, 6496, 6, 908, 6, 94786, 3029, 433, 2357, 6, 10814, 277, 3029, 6, 469, 8783, 78, 6, 289, 22980, 523, 24439, 24439, 2781, 301, 2689, 94786, 3029, 433, 38672, 433, 2357, 6, 10814, 277, 3029, 518, 19835, 2357, 1375] ...`
- tokens: `['El', 'à', "'", ' li', "'", ' lak', 'ö', ' it', 'ä', "'", ' ts', 'ar', 'ö', "'", ' E', 'ju', 'o', "'", ' w', 'ò', ' ch', 'ì', 'ì', ' er', 'el', 'oo', ' lak', 'ö', ' it', 'ï', ' it', 'ä', "'", ' ts', 'ar', 'ö', "',", ' ej', 'ä', ' rel'] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

**GPT-4o / GPT-5.x (o200k_base)** — 55 tokens, round-trip ✅
- ids: `[4422, 708, 6, 3476, 6, 20309, 573, 480, 450, 6, 6601, 277, 573, 6, 457, 4734, 78, 6, 286, 3088, 31996, 3790, 1111, 296, 3782, 20309, 573, 480, 9954, 480, 450, 6, 6601, 277, 573, 787, 11665, 450, 1536, 3088] ...`
- tokens: `['El', 'à', "'", ' li', "'", ' lak', 'ö', ' it', 'ä', "'", ' ts', 'ar', 'ö', "'", ' E', 'ju', 'o', "'", ' w', 'ò', ' chì', 'ì', ' er', 'el', 'oo', ' lak', 'ö', ' it', 'ï', ' it', 'ä', "'", ' ts', 'ar', 'ö', "',", ' ej', 'ä', ' rel', 'ò'] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

**Gemma 4** — 55 tokens, round-trip ✅
- ids: `[4976, 236937, 236789, 4510, 236789, 39030, 237001, 625, 236970, 236789, 182511, 237001, 236789, 645, 6686, 236748, 236789, 515, 237493, 101058, 237241, 2087, 535, 5008, 39030, 237001, 625, 238527, 625, 236970, 236789, 182511, 237001, 963, 9253, 236970, 1151, 237493, 237493, 515] ...`
- tokens: `['El', 'à', "'", '▁li', "'", '▁lak', 'ö', '▁it', 'ä', "'", '▁tsar', 'ö', "'", '▁E', 'ju', 'o', "'", '▁w', 'ò', '▁chì', 'ì', '▁er', 'el', 'oo', '▁lak', 'ö', '▁it', 'ï', '▁it', 'ä', "'", '▁tsar', 'ö', "',", '▁ej', 'ä', '▁rel', 'ò', 'ò', '▁w'] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

**Meta Muse Glimmer** — 56 tokens, round-trip ✅
- ids: `[4098, 696, 19, 6579, 19, 37304, 828, 536, 688, 19, 15588, 281, 828, 19, 427, 6658, 91, 19, 306, 3156, 522, 2077, 2077, 1388, 301, 6937, 37304, 828, 536, 14323, 536, 688, 19, 15588, 281, 828, 858, 9392, 688, 1355] ...`
- tokens: `['El', 'Ãł', "'", 'Ġli', "'", 'Ġlak', 'Ã¶', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar', 'Ã¶', "'", 'ĠE', 'ju', 'o', "'", 'Ġw', 'Ã²', 'Ġch', 'Ã¬', 'Ã¬', 'Ġer', 'el', 'oo', 'Ġlak', 'Ã¶', 'Ġit', 'Ã¯', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar', 'Ã¶', "',", 'Ġej', 'Ã¤', 'Ġrel'] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

**Mistral Large 3** — 51 tokens, round-trip ❌
- ids: `[4168, 1224, 1039, 1978, 1039, 50878, 1246, 1276, 1228, 1039, 2392, 1277, 1246, 10573, 5517, 1111, 1039, 1119, 1242, 1331, 1236, 1236, 1258, 9952, 85436, 1246, 1276, 1239, 1276, 1228, 1039, 2392, 1277, 1246, 2096, 9472, 1228, 3934, 1242, 1242] ...`
- tokens: `['El', 'à', "'", 'li', "'", 'lak', 'ö', 'it', 'ä', "'", 'ts', 'ar', 'ö', "'E", 'ju', 'o', "'", 'w', 'ò', 'ch', 'ì', 'ì', 'er', 'elo', 'olak', 'ö', 'it', 'ï', 'it', 'ä', "'", 'ts', 'ar', 'ö', "',", 'ej', 'ä', 'rel', 'ò', 'ò'] ...`
- decoded: `Elà'li'laköitä'tsarö'Ejuo'wòchììereloolaköitïitä'tsarö',ejärelòòwjíjiàjme'Iä'ju`

**Qwen3.8** — 55 tokens, round-trip ✅
- ids: `[6374, 6161, 6, 870, 6, 90456, 2862, 424, 2230, 6, 10277, 277, 2862, 6, 458, 8350, 78, 6, 288, 21502, 236005, 22796, 2627, 300, 2537, 90456, 2862, 424, 36328, 424, 2230, 6, 10277, 277, 2862, 504, 18696, 2230, 1303, 21502] ...`
- tokens: `['El', 'Ãł', "'", 'Ġli', "'", 'Ġlak', 'Ã¶', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar', 'Ã¶', "'", 'ĠE', 'ju', 'o', "'", 'Ġw', 'Ã²', 'ĠchÃ¬', 'Ã¬', 'Ġer', 'el', 'oo', 'Ġlak', 'Ã¶', 'Ġit', 'Ã¯', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar', 'Ã¶', "',", 'Ġej', 'Ã¤', 'Ġrel', 'Ã²'] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

**DeepSeek-V4-Flash** — 57 tokens, round-trip ✅
- ids: `[8587, 3221, 9, 9573, 9, 92198, 2061, 436, 1419, 9, 30060, 287, 2061, 9, 446, 13326, 81, 9, 281, 8644, 537, 10910, 10910, 1843, 317, 6379, 92198, 2061, 436, 16709, 436, 1419, 9, 30060, 287, 2061, 1780, 18816, 1419, 1135] ...`
- tokens: `['El', 'Ãł', "'", 'Ġli', "'", 'Ġlak', 'Ã¶', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar', 'Ã¶', "'", 'ĠE', 'ju', 'o', "'", 'Ġw', 'Ã²', 'Ġch', 'Ã¬', 'Ã¬', 'Ġer', 'el', 'oo', 'Ġlak', 'Ã¶', 'Ġit', 'Ã¯', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar', 'Ã¶', "',", 'Ġej', 'Ã¤', 'Ġrel'] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

**GLM-5.2** — 56 tokens, round-trip ✅
- ids: `[6582, 6362, 6, 898, 6, 92899, 2956, 432, 2305, 6, 10586, 277, 2956, 6, 468, 8612, 78, 6, 289, 22135, 521, 23466, 23466, 2714, 301, 2624, 92899, 2956, 432, 37377, 432, 2305, 6, 10586, 277, 2956, 516, 19243, 2305, 1351] ...`
- tokens: `['El', 'Ãł', "'", 'Ġli', "'", 'Ġlak', 'Ã¶', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar', 'Ã¶', "'", 'ĠE', 'ju', 'o', "'", 'Ġw', 'Ã²', 'Ġch', 'Ã¬', 'Ã¬', 'Ġer', 'el', 'oo', 'Ġlak', 'Ã¶', 'Ġit', 'Ã¯', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar', 'Ã¶', "',", 'Ġej', 'Ã¤', 'Ġrel'] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

**Kimi K2.6** — 59 tokens, round-trip ✅
- ids: `[9903, 10615, 6, 1219, 6, 111150, 5954, 483, 4466, 6, 15883, 287, 5954, 6, 606, 20009, 78, 6, 284, 19306, 650, 25153, 25153, 7194, 323, 2228, 111150, 5954, 483, 44187, 483, 4466, 6, 15883, 287, 5954, 945, 54962, 4466, 1900] ...`
- tokens: `['El', 'Ãł', "'", 'Ġli', "'", 'Ġlak', 'Ã¶', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar', 'Ã¶', "'", 'ĠE', 'ju', 'o', "'", 'Ġw', 'Ã²', 'Ġch', 'Ã¬', 'Ã¬', 'Ġer', 'el', 'oo', 'Ġlak', 'Ã¶', 'Ġit', 'Ã¯', 'Ġit', 'Ã¤', "'", 'Ġts', 'ar', 'Ã¶', "',", 'Ġej', 'Ã¤', 'Ġrel'] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

**NLLB-200** — 54 tokens, round-trip ❌
- ids: `[1446, 248198, 248116, 177, 248116, 4732, 248224, 796, 248164, 248116, 165814, 248224, 248116, 126, 488, 248064, 248116, 4354, 10696, 248429, 342, 706, 248064, 4732, 248224, 796, 248654, 796, 248164, 248116, 165814, 248224, 8597, 23, 15170, 52069, 248377, 248377, 40, 248297] ...`
- tokens: `['▁El', 'à', "'", '▁li', "'", '▁lak', 'ö', '▁it', 'ä', "'", '▁tsar', 'ö', "'", '▁E', 'ju', 'o', "'", '▁wò', '▁chì', 'ì', '▁er', 'elo', 'o', '▁lak', 'ö', '▁it', 'ï', '▁it', 'ä', "'", '▁tsar', 'ö', "',", '▁e', 'jä', '▁rel', 'ò', 'ò', '▁w', 'ž'] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

**ByT5 (pure byte-level)** — 123 tokens, round-trip ✅
- ids: `[72, 111, 198, 163, 42, 35, 111, 108, 42, 35, 111, 100, 110, 198, 185, 35, 108, 119, 198, 167, 42, 35, 119, 118, 100, 117, 198, 185, 42, 35, 72, 109, 120, 114, 42, 35, 122, 198, 181, 35] ...`
- tokens: `['E', 'l', 'Ã', '\xa0', "'", ' ', 'l', 'i', "'", ' ', 'l', 'a', 'k', 'Ã', '¶', ' ', 'i', 't', 'Ã', '¤', "'", ' ', 't', 's', 'a', 'r', 'Ã', '¶', "'", ' ', 'E', 'j', 'u', 'o', "'", ' ', 'w', 'Ã', '²', ' '] ...`
- decoded: `Elà' li' lakö itä' tsarö' Ejuo' wò chìì ereloo lakö itï itä' tsarö', ejä relòò wžjí jià jmžž e'Iä'ju…`

---
### cuc — Jau² jm⁴³

**Source text (first 100 chars):**
> Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…

**Tachiwin (ours)** — 48 tokens, round-trip ✅
- ids: `[325, 760, 11450, 2306, 1689, 40084, 3179, 760, 21534, 8998, 40084, 1192, 1931, 542, 746, 622, 760, 4401, 787, 824, 1256, 613, 2306, 3830, 779, 770, 3262, 711, 760, 10312, 1256, 613, 2306, 3830, 57387, 5655, 40255, 350, 48964, 408] ...`
- tokens: `['L', 'Ãł', 'Ġje', 'Å¾', 'Ġchi', 'Ã¨Ġ', 'iĠsi', 'Ãł', 'ĠTe', 'iĠchi', 'Ã¨Ġ', 'uâĢĻ', 'jm', ',Ġ', 'aâĢĻ', 'si', 'Ãł', 'Ġjni', 'aĠs', 'Ã¬', 'Ġng', 'Ã«', 'Å¾', 'Ġu', 'ju', 'Ã¶', 'Ġki', 'eĠt', 'Ãł', 'lÃł', 'Ġng', 'Ã«', 'Å¾', 'Ġu', 'Ã¶Ġj', 'Ã±Ãł', 'ĠliĠk', 'e', 'Ã¹Ġ', 'Â'] ...`
- decoded: `Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…`

**GPT-2** — 66 tokens, round-trip ✅
- ids: `[43, 24247, 11223, 129, 122, 33166, 14064, 1312, 33721, 24247, 1665, 72, 33166, 14064, 334, 447, 247, 73, 76, 11, 257, 447, 247, 13396, 24247, 474, 18142, 264, 127, 105, 23370, 26689, 129, 122, 334, 14396, 9101, 479, 494, 256] ...`
- tokens: `['L', 'Ãł', 'Ġje', 'Å', '¾', 'Ġchi', 'Ã¨', 'Ġi', 'Ġsi', 'Ãł', 'ĠTe', 'i', 'Ġchi', 'Ã¨', 'Ġu', 'âĢ', 'Ļ', 'j', 'm', ',', 'Ġa', 'âĢ', 'Ļ', 'si', 'Ãł', 'Ġj', 'nia', 'Ġs', 'Ã', '¬', 'Ġng', 'Ã«', 'Å', '¾', 'Ġu', 'ju', 'Ã¶', 'Ġk', 'ie', 'Ġt'] ...`
- decoded: `Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 58 tokens, round-trip ✅
- ids: `[43, 6496, 4864, 12453, 26883, 4558, 602, 4502, 6496, 2722, 72, 26883, 4558, 577, 529, 67039, 11, 264, 753, 72, 6496, 503, 21557, 274, 24439, 7933, 12456, 12453, 577, 8783, 3029, 597, 648, 259, 6496, 75, 6496, 7933, 12456, 12453] ...`
- tokens: `['L', 'à', ' je', 'ž', ' chi', 'è', ' i', ' si', 'à', ' Te', 'i', ' chi', 'è', ' u', '’', 'jm', ',', ' a', '’s', 'i', 'à', ' j', 'nia', ' s', 'ì', ' ng', 'ë', 'ž', ' u', 'ju', 'ö', ' k', 'ie', ' t', 'à', 'l', 'à', ' ng', 'ë', 'ž'] ...`
- decoded: `Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…`

**GPT-4o / GPT-5.x (o200k_base)** — 54 tokens, round-trip ✅
- ids: `[43, 708, 1264, 1018, 13069, 957, 575, 1784, 708, 2673, 72, 13069, 957, 337, 438, 69493, 11, 261, 802, 72, 708, 441, 17744, 85726, 1657, 1730, 1018, 337, 4734, 573, 36301, 125867, 75, 708, 1657, 1730, 1018, 337, 573, 441] ...`
- tokens: `['L', 'à', ' je', 'ž', ' chi', 'è', ' i', ' si', 'à', ' Te', 'i', ' chi', 'è', ' u', '’', 'jm', ',', ' a', '’s', 'i', 'à', ' j', 'nia', ' sì', ' ng', 'ë', 'ž', ' u', 'ju', 'ö', ' kie', ' tà', 'l', 'à', ' ng', 'ë', 'ž', ' u', 'ö', ' j'] ...`
- decoded: `Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…`

**Gemma 4** — 54 tokens, round-trip ✅
- ids: `[228118, 2185, 237157, 8665, 237022, 858, 2083, 236937, 2474, 236747, 8665, 237022, 559, 236858, 69341, 236764, 496, 236858, 5399, 236937, 673, 14226, 111178, 3375, 237542, 237157, 559, 6686, 237001, 102380, 494, 236937, 65387, 3375, 237542, 237157, 559, 237001, 673, 237168] ...`
- tokens: `['Là', '▁je', 'ž', '▁chi', 'è', '▁i', '▁si', 'à', '▁Te', 'i', '▁chi', 'è', '▁u', '’', 'jm', ',', '▁a', '’', 'si', 'à', '▁j', 'nia', '▁sì', '▁ng', 'ë', 'ž', '▁u', 'ju', 'ö', '▁kie', '▁t', 'à', 'là', '▁ng', 'ë', 'ž', '▁u', 'ö', '▁j', 'ñ'] ...`
- decoded: `Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…`

**Meta Muse Glimmer** — 55 tokens, round-trip ✅
- ids: `[153647, 1997, 1676, 9552, 1459, 597, 1567, 696, 2600, 85, 9552, 1459, 1093, 524, 25945, 24, 262, 1082, 85, 696, 493, 9514, 101613, 1306, 1207, 1676, 1093, 6658, 828, 72296, 260, 696, 88, 696, 1306, 1207, 1676, 1093, 828, 493] ...`
- tokens: `['LÃł', 'Ġje', 'Å¾', 'Ġchi', 'Ã¨', 'Ġi', 'Ġsi', 'Ãł', 'ĠTe', 'i', 'Ġchi', 'Ã¨', 'Ġu', 'âĢĻ', 'jm', ',', 'Ġa', 'âĢĻs', 'i', 'Ãł', 'Ġj', 'nia', 'ĠsÃ¬', 'Ġng', 'Ã«', 'Å¾', 'Ġu', 'ju', 'Ã¶', 'Ġkie', 'Ġt', 'Ãł', 'l', 'Ãł', 'Ġng', 'Ã«', 'Å¾', 'Ġu', 'Ã¶', 'Ġj'] ...`
- decoded: `Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…`

**Mistral Large 3** — 44 tokens, round-trip ❌
- ids: `[1076, 1224, 2548, 7704, 1232, 6364, 1224, 9510, 29400, 1232, 7657, 1109, 1044, 5809, 1224, 1106, 106438, 1236, 1716, 1235, 42673, 1246, 1107, 3293, 1224, 1108, 1224, 1716, 1235, 1117, 1246, 1106, 1241, 1224, 10683, 1249, 1181, 1978, 1224, 1044] ...`
- tokens: `['L', 'à', 'je', 'chi', 'è', 'isi', 'à', 'Te', 'ichi', 'è', 'uj', 'm', ',', 'asi', 'à', 'j', 'nias', 'ì', 'ng', 'ë', 'uju', 'ö', 'k', 'iet', 'à', 'l', 'à', 'ng', 'ë', 'u', 'ö', 'j', 'ñ', 'à', 'like', 'ù', 'µ', 'li', 'à', ','] ...`
- decoded: `LàjechièisiàTeichièujm,asiàjniasìngëujuökietàlàngëuöjñàlikeùµlià,liöwajä`

**Qwen3.8** — 53 tokens, round-trip ✅
- ids: `[43, 6161, 4606, 11828, 24977, 4311, 585, 4259, 6161, 2568, 72, 24977, 4311, 560, 515, 63713, 11, 264, 725, 72, 6161, 492, 20249, 187179, 7531, 11831, 11828, 560, 8350, 2862, 163697, 224866, 177053, 7531, 11831, 11828, 560, 2862, 492, 5476] ...`
- tokens: `['L', 'Ãł', 'Ġje', 'Å¾', 'Ġchi', 'Ã¨', 'Ġi', 'Ġsi', 'Ãł', 'ĠTe', 'i', 'Ġchi', 'Ã¨', 'Ġu', 'âĢĻ', 'jm', ',', 'Ġa', 'âĢĻs', 'i', 'Ãł', 'Ġj', 'nia', 'ĠsÃ¬', 'Ġng', 'Ã«', 'Å¾', 'Ġu', 'ju', 'Ã¶', 'Ġkie', 'ĠtÃł', 'lÃł', 'Ġng', 'Ã«', 'Å¾', 'Ġu', 'Ã¶', 'Ġj', 'Ã±'] ...`
- decoded: `Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…`

**DeepSeek-V4-Flash** — 55 tokens, round-trip ✅
- ids: `[46, 3221, 3891, 3634, 23442, 2666, 1008, 3152, 3221, 2242, 75, 23442, 2666, 549, 442, 40056, 14, 260, 442, 8441, 3221, 597, 13346, 269, 10910, 16819, 11241, 3634, 549, 13326, 2061, 124680, 259, 3221, 115315, 16819, 11241, 3634, 549, 2061] ...`
- tokens: `['L', 'Ãł', 'Ġje', 'Å¾', 'Ġchi', 'Ã¨', 'Ġi', 'Ġsi', 'Ãł', 'ĠTe', 'i', 'Ġchi', 'Ã¨', 'Ġu', 'âĢĻ', 'jm', ',', 'Ġa', 'âĢĻ', 'si', 'Ãł', 'Ġj', 'nia', 'Ġs', 'Ã¬', 'Ġng', 'Ã«', 'Å¾', 'Ġu', 'ju', 'Ã¶', 'Ġkie', 'Ġt', 'Ãł', 'lÃł', 'Ġng', 'Ã«', 'Å¾', 'Ġu', 'Ã¶'] ...`
- decoded: `Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…`

**GLM-5.2** — 56 tokens, round-trip ✅
- ids: `[43, 6362, 4759, 12170, 25718, 4458, 600, 4403, 6362, 2655, 72, 25718, 4458, 575, 527, 65459, 11, 264, 748, 72, 6362, 502, 20841, 274, 23466, 7777, 12173, 12170, 575, 8612, 2956, 144338, 259, 6362, 147085, 7777, 12173, 12170, 575, 2956] ...`
- tokens: `['L', 'Ãł', 'Ġje', 'Å¾', 'Ġchi', 'Ã¨', 'Ġi', 'Ġsi', 'Ãł', 'ĠTe', 'i', 'Ġchi', 'Ã¨', 'Ġu', 'âĢĻ', 'jm', ',', 'Ġa', 'âĢĻs', 'i', 'Ãł', 'Ġj', 'nia', 'Ġs', 'Ã¬', 'Ġng', 'Ã«', 'Å¾', 'Ġu', 'ju', 'Ã¶', 'Ġkie', 'Ġt', 'Ãł', 'lÃł', 'Ġng', 'Ã«', 'Å¾', 'Ġu', 'Ã¶'] ...`
- decoded: `Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…`

**Kimi K2.6** — 58 tokens, round-trip ✅
- ids: `[43, 10615, 9361, 8905, 56071, 7792, 1032, 13706, 10615, 4254, 72, 56071, 7792, 389, 553, 69563, 11, 261, 824, 72, 10615, 712, 32480, 278, 25153, 14816, 7863, 8905, 389, 20009, 5954, 718, 1010, 258, 10615, 75, 10615, 14816, 7863, 8905] ...`
- tokens: `['L', 'Ãł', 'Ġje', 'Å¾', 'Ġchi', 'Ã¨', 'Ġi', 'Ġsi', 'Ãł', 'ĠTe', 'i', 'Ġchi', 'Ã¨', 'Ġu', 'âĢĻ', 'jm', ',', 'Ġa', 'âĢĻs', 'i', 'Ãł', 'Ġj', 'nia', 'Ġs', 'Ã¬', 'Ġng', 'Ã«', 'Å¾', 'Ġu', 'ju', 'Ã¶', 'Ġk', 'ie', 'Ġt', 'Ãł', 'l', 'Ãł', 'Ġng', 'Ã«', 'Å¾'] ...`
- decoded: `Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…`

**NLLB-200** — 49 tokens, round-trip ❌
- ids: `[61211, 179333, 1001, 248256, 30, 219, 248198, 225500, 1001, 248256, 78, 3, 34660, 248079, 9, 3, 171, 248198, 61, 7327, 5763, 175, 248170, 248297, 101890, 248224, 17967, 16567, 23127, 175, 248170, 248297, 78, 248224, 61, 248428, 248198, 177, 264, 248742] ...`
- tokens: `['▁Là', '▁jež', '▁chi', 'è', '▁i', '▁si', 'à', '▁Tei', '▁chi', 'è', '▁u', '<unk>', 'jm', ',', '▁a', '<unk>', 'si', 'à', '▁j', 'nia', '▁sì', '▁ng', 'ë', 'ž', '▁uju', 'ö', '▁kie', '▁tà', 'là', '▁ng', 'ë', 'ž', '▁u', 'ö', '▁j', 'ñ', 'à', '▁li', '▁ke', 'ù'] ...`
- decoded: `Là jež chiè i sià Tei chiè u<unk>jm, a<unk>sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù μ lià, …`

**ByT5 (pure byte-level)** — 129 tokens, round-trip ✅
- ids: `[79, 198, 163, 35, 109, 104, 200, 193, 35, 102, 107, 108, 198, 171, 35, 108, 35, 118, 108, 198, 163, 35, 87, 104, 108, 35, 102, 107, 108, 198, 171, 35, 120, 229, 131, 156, 109, 112, 47, 35] ...`
- tokens: `['L', 'Ã', '\xa0', ' ', 'j', 'e', 'Å', '¾', ' ', 'c', 'h', 'i', 'Ã', '¨', ' ', 'i', ' ', 's', 'i', 'Ã', '\xa0', ' ', 'T', 'e', 'i', ' ', 'c', 'h', 'i', 'Ã', '¨', ' ', 'u', 'â', '\x80', '\x99', 'j', 'm', ',', ' '] ...`
- decoded: `Là jež chiè i sià Tei chiè u’jm, a’sià jnia sì ngëž ujuö kie tàlà ngëž uö jñà li keù µ lià, liö wajä…`

---
### cco — Jmíiˊ

**Source text (first 100 chars):**
> Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…

**Tachiwin (ours)** — 46 tokens, round-trip ✅
- ids: `[317, 27793, 29562, 1216, 1044, 548, 10709, 326, 8087, 1162, 8087, 1164, 959, 1162, 8087, 636, 51886, 326, 8087, 554, 11969, 326, 8087, 638, 5911, 11143, 861, 42493, 9525, 982, 351, 8087, 1162, 956, 642, 1484, 539, 1026, 861, 1035] ...`
- tokens: `['D', 'zÃ¤', 'ĠAn', '.ĠM', 'og', 'iĠ', '44Ġ', 'M', 'Ã¯Ã¯', 'ĠM', 'Ã¯Ã¯', 'Ġla', 'oâĢĻ', 'ĠM', 'Ã¯Ã¯', 'Ġy', 'Ã»nĠ', 'M', 'Ã¯Ã¯', 'Ġt', 'Ã¤nĠ', 'M', 'Ã¯Ã¯', 'Ġd', 'za', 'oĠS', 'ha', 'aĠjn', 'enĠj', 'eeĠ', 'f', 'Ã¯Ã¯', 'ĠM', 'Ã¯', 'mo', 'oĠb', 'aĠ', 'eĠs', 'ha', 'aĠlaĠ'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…`

**GPT-2** — 63 tokens, round-trip ✅
- ids: `[35, 89, 11033, 1052, 13, 30926, 72, 5846, 337, 26884, 26884, 337, 26884, 26884, 300, 5488, 447, 247, 337, 26884, 26884, 331, 42324, 77, 337, 26884, 26884, 256, 11033, 77, 337, 26884, 26884, 288, 4496, 78, 911, 7252, 474, 38572] ...`
- tokens: `['D', 'z', 'Ã¤', 'ĠAn', '.', 'ĠMog', 'i', 'Ġ44', 'ĠM', 'Ã¯', 'Ã¯', 'ĠM', 'Ã¯', 'Ã¯', 'Ġl', 'ao', 'âĢ', 'Ļ', 'ĠM', 'Ã¯', 'Ã¯', 'Ġy', 'Ã»', 'n', 'ĠM', 'Ã¯', 'Ã¯', 'Ġt', 'Ã¤', 'n', 'ĠM', 'Ã¯', 'Ã¯', 'Ġd', 'za', 'o', 'ĠSh', 'aa', 'Ġj', 'nen'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 60 tokens, round-trip ✅
- ids: `[35, 89, 2357, 1556, 13, 61021, 72, 220, 2096, 386, 38672, 38672, 386, 38672, 38672, 1208, 78, 529, 386, 38672, 38672, 379, 30872, 77, 386, 38672, 38672, 259, 15492, 386, 38672, 38672, 26802, 3524, 1443, 5418, 503, 12778, 503, 2176] ...`
- tokens: `['D', 'z', 'ä', ' An', '.', ' Mog', 'i', ' ', '44', ' M', 'ï', 'ï', ' M', 'ï', 'ï', ' la', 'o', '’', ' M', 'ï', 'ï', ' y', 'û', 'n', ' M', 'ï', 'ï', ' t', 'än', ' M', 'ï', 'ï', ' dz', 'ao', ' Sh', 'aa', ' j', 'nen', ' j', 'ee'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…`

**GPT-4o / GPT-5.x (o200k_base)** — 54 tokens, round-trip ✅
- ids: `[136627, 450, 1689, 13, 391, 40686, 220, 3336, 391, 9954, 9954, 391, 9954, 9954, 128440, 438, 391, 9954, 9954, 342, 109221, 391, 9954, 9954, 45899, 391, 9954, 9954, 272, 189005, 31801, 64, 441, 2542, 1264, 68, 285, 9954, 9954, 391] ...`
- tokens: `['Dz', 'ä', ' An', '.', ' M', 'ogi', ' ', '44', ' M', 'ï', 'ï', ' M', 'ï', 'ï', ' lao', '’', ' M', 'ï', 'ï', ' y', 'ûn', ' M', 'ï', 'ï', ' tän', ' M', 'ï', 'ï', ' d', 'zao', ' Sha', 'a', ' j', 'nen', ' je', 'e', ' f', 'ï', 'ï', ' M'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…`

**Gemma 4** — 56 tokens, round-trip ✅
- ids: `[136287, 236970, 1455, 236761, 587, 40521, 236743, 236812, 236812, 587, 238527, 238527, 587, 238527, 238527, 98673, 236858, 587, 238527, 238527, 570, 157504, 587, 238527, 238527, 103480, 587, 238527, 238527, 513, 2275, 236748, 1705, 9236, 673, 5516, 139454, 517, 238527, 238527] ...`
- tokens: `['Dz', 'ä', '▁An', '.', '▁M', 'ogi', '▁', '4', '4', '▁M', 'ï', 'ï', '▁M', 'ï', 'ï', '▁lao', '’', '▁M', 'ï', 'ï', '▁y', 'ûn', '▁M', 'ï', 'ï', '▁tän', '▁M', 'ï', 'ï', '▁d', 'za', 'o', '▁Sh', 'aa', '▁j', 'nen', '▁jee', '▁f', 'ï', 'ï'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…`

**Meta Muse Glimmer** — 56 tokens, round-trip ✅
- ids: `[82976, 688, 1223, 26, 376, 51139, 220, 2859, 376, 14323, 14323, 376, 14323, 14323, 33838, 524, 376, 14323, 14323, 386, 120682, 376, 14323, 14323, 77976, 376, 14323, 14323, 269, 1790, 91, 1993, 6194, 493, 3459, 1997, 81, 288, 14323, 14323] ...`
- tokens: `['Dz', 'Ã¤', 'ĠAn', '.', 'ĠM', 'ogi', 'Ġ', '44', 'ĠM', 'Ã¯', 'Ã¯', 'ĠM', 'Ã¯', 'Ã¯', 'Ġlao', 'âĢĻ', 'ĠM', 'Ã¯', 'Ã¯', 'Ġy', 'Ã»n', 'ĠM', 'Ã¯', 'Ã¯', 'ĠtÃ¤n', 'ĠM', 'Ã¯', 'Ã¯', 'Ġd', 'za', 'o', 'ĠSh', 'aa', 'Ġj', 'nen', 'Ġje', 'e', 'Ġf', 'Ã¯', 'Ã¯'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…`

**Mistral Large 3** — 55 tokens, round-trip ❌
- ids: `[1068, 1122, 1228, 4051, 4700, 44067, 1052, 1052, 1077, 1239, 1239, 1077, 1239, 1239, 2584, 1111, 1077, 1239, 1239, 1121, 1251, 1110, 1077, 1239, 1239, 1116, 1228, 1110, 1077, 1239, 1239, 1100, 2712, 1111, 104758, 2146, 5364, 2548, 2263, 1239] ...`
- tokens: `['D', 'z', 'ä', 'An', '.M', 'ogi', '4', '4', 'M', 'ï', 'ï', 'M', 'ï', 'ï', 'la', 'o', 'M', 'ï', 'ï', 'y', 'û', 'n', 'M', 'ï', 'ï', 't', 'ä', 'n', 'M', 'ï', 'ï', 'd', 'za', 'o', 'Sha', 'aj', 'nen', 'je', 'ef', 'ï'] ...`
- decoded: `DzäAn.Mogi44MïïMïïlaoMïïyûnMïïtänMïïdzaoShaajnenjeefïïMïmoobaeshaalaDzämïï.J`

**Qwen3.8** — 58 tokens, round-trip ✅
- ids: `[35, 89, 2230, 1473, 13, 57899, 72, 220, 19, 19, 380, 36328, 36328, 380, 36328, 36328, 171148, 515, 380, 36328, 36328, 374, 28799, 77, 380, 36328, 36328, 183156, 380, 36328, 36328, 24899, 3331, 1369, 5137, 492, 12137, 492, 2059, 281] ...`
- tokens: `['D', 'z', 'Ã¤', 'ĠAn', '.', 'ĠMog', 'i', 'Ġ', '4', '4', 'ĠM', 'Ã¯', 'Ã¯', 'ĠM', 'Ã¯', 'Ã¯', 'Ġlao', 'âĢĻ', 'ĠM', 'Ã¯', 'Ã¯', 'Ġy', 'Ã»', 'n', 'ĠM', 'Ã¯', 'Ã¯', 'ĠtÃ¤n', 'ĠM', 'Ã¯', 'Ã¯', 'Ġdz', 'ao', 'ĠSh', 'aa', 'Ġj', 'nen', 'Ġj', 'ee', 'Ġf'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…`

**DeepSeek-V4-Flash** — 60 tokens, round-trip ✅
- ids: `[38, 92, 1419, 1417, 16, 373, 66130, 223, 2240, 373, 16709, 16709, 373, 16709, 16709, 847, 81, 442, 373, 16709, 16709, 383, 19258, 80, 373, 16709, 16709, 259, 8243, 373, 16709, 16709, 283, 3373, 81, 2009, 7478, 597, 10026, 597] ...`
- tokens: `['D', 'z', 'Ã¤', 'ĠAn', '.', 'ĠM', 'ogi', 'Ġ', '44', 'ĠM', 'Ã¯', 'Ã¯', 'ĠM', 'Ã¯', 'Ã¯', 'Ġla', 'o', 'âĢĻ', 'ĠM', 'Ã¯', 'Ã¯', 'Ġy', 'Ã»', 'n', 'ĠM', 'Ã¯', 'Ã¯', 'Ġt', 'Ã¤n', 'ĠM', 'Ã¯', 'Ã¯', 'Ġd', 'za', 'o', 'ĠSh', 'aa', 'Ġj', 'nen', 'Ġj'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…`

**GLM-5.2** — 58 tokens, round-trip ✅
- ids: `[35, 89, 2305, 1527, 13, 59505, 72, 220, 101723, 386, 37377, 37377, 386, 37377, 37377, 141100, 527, 386, 37377, 37377, 379, 29657, 77, 386, 37377, 37377, 140231, 386, 37377, 37377, 25638, 3441, 1417, 5305, 502, 12489, 502, 2127, 282, 37377] ...`
- tokens: `['D', 'z', 'Ã¤', 'ĠAn', '.', 'ĠMog', 'i', 'Ġ', '44', 'ĠM', 'Ã¯', 'Ã¯', 'ĠM', 'Ã¯', 'Ã¯', 'Ġlao', 'âĢĻ', 'ĠM', 'Ã¯', 'Ã¯', 'Ġy', 'Ã»', 'n', 'ĠM', 'Ã¯', 'Ã¯', 'ĠtÃ¤n', 'ĠM', 'Ã¯', 'Ã¯', 'Ġdz', 'ao', 'ĠSh', 'aa', 'Ġj', 'nen', 'Ġj', 'ee', 'Ġf', 'Ã¯'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…`

**Kimi K2.6** — 59 tokens, round-trip ✅
- ids: `[35, 89, 4466, 2558, 13, 456, 80417, 220, 4011, 456, 44187, 44187, 456, 44187, 44187, 2917, 78, 553, 456, 44187, 44187, 364, 37401, 77, 456, 44187, 44187, 258, 31332, 456, 44187, 44187, 59116, 6681, 2565, 7028, 712, 64861, 712, 2111] ...`
- tokens: `['D', 'z', 'Ã¤', 'ĠAn', '.', 'ĠM', 'ogi', 'Ġ', '44', 'ĠM', 'Ã¯', 'Ã¯', 'ĠM', 'Ã¯', 'Ã¯', 'Ġla', 'o', 'âĢĻ', 'ĠM', 'Ã¯', 'Ã¯', 'Ġy', 'Ã»', 'n', 'ĠM', 'Ã¯', 'Ã¯', 'Ġt', 'Ã¤n', 'ĠM', 'Ã¯', 'Ã¯', 'Ġdz', 'ao', 'ĠSh', 'aa', 'Ġj', 'nen', 'Ġj', 'ee'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…`

**NLLB-200** — 45 tokens, round-trip ❌
- ids: `[45557, 248164, 544, 248075, 72, 5863, 13545, 72, 22607, 72, 22607, 7918, 3, 72, 22607, 35, 20299, 72, 22607, 20317, 72, 22607, 13, 26780, 83, 9166, 61, 2416, 70976, 42, 22607, 72, 248654, 29235, 161, 23, 3003, 248060, 82, 45557] ...`
- tokens: `['▁Dz', 'ä', '▁An', '.', '▁M', 'ogi', '▁44', '▁M', 'ïï', '▁M', 'ïï', '▁lao', '<unk>', '▁M', 'ïï', '▁y', 'ûn', '▁M', 'ïï', '▁tän', '▁M', 'ïï', '▁d', 'zao', '▁S', 'haa', '▁j', 'nen', '▁jee', '▁f', 'ïï', '▁M', 'ï', 'moo', '▁ba', '▁e', '▁sha', 'a', '▁la', '▁Dz'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao<unk> Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämï…`

**ByT5 (pure byte-level)** — 124 tokens, round-trip ✅
- ids: `[71, 125, 198, 167, 35, 68, 113, 49, 35, 80, 114, 106, 108, 35, 55, 55, 35, 80, 198, 178, 198, 178, 35, 80, 198, 178, 198, 178, 35, 111, 100, 114, 229, 131, 156, 35, 80, 198, 178, 198] ...`
- tokens: `['D', 'z', 'Ã', '¤', ' ', 'A', 'n', '.', ' ', 'M', 'o', 'g', 'i', ' ', '4', '4', ' ', 'M', 'Ã', '¯', 'Ã', '¯', ' ', 'M', 'Ã', '¯', 'Ã', '¯', ' ', 'l', 'a', 'o', 'â', '\x80', '\x99', ' ', 'M', 'Ã', '¯', 'Ã'] ...`
- decoded: `Dzä An. Mogi 44 Mïï Mïï lao’ Mïï yûn Mïï tän Mïï dzao Shaa jnen jee fïï Mïmoo ba e shaa la Dzämïï. J…`

---
### coz — Chocholtec

**Source text (first 100 chars):**
> VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …

**Tachiwin (ours)** — 35 tokens, round-trip ✅
- ids: `[14979, 1607, 62489, 712, 39386, 30075, 62489, 8231, 882, 28404, 956, 561, 952, 56391, 1030, 752, 3698, 1229, 62489, 712, 1198, 4001, 17943, 834, 3698, 1229, 62489, 736, 1385, 25449, 712, 39386, 653, 18077, 1506]`
- tokens: `['VII', '.ĠD', 'olli', 'ex', 'rÃ¯', ',Ġds', 'olli', 'eĠts', 'ang', 'axr', 'Ã¯', 'Ġn', 'uĠt', 'ingi', 'eĠd', 'su', 'aĠniĠ', 'ds', 'olli', 'ex', 'ru', 'Ã«Ġx', 'adÃ«', 'Ġnd', 'aĠniĠ', 'ds', 'olli', 'eĠn', 'iĠd', 'ugi', 'ex', 'rÃ¯', 'Ġx', 'Ã¤,Ġ', 'âĢ¦']`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

**GPT-2** — 52 tokens, round-trip ✅
- ids: `[45529, 13, 22209, 494, 87, 81, 26884, 11, 288, 568, 297, 494, 40379, 648, 897, 81, 26884, 14364, 256, 278, 494, 288, 2385, 64, 37628, 288, 568, 297, 494, 87, 622, 26689, 2124, 324, 26689, 299, 6814, 37628, 288, 568] ...`
- tokens: `['VII', '.', 'ĠDoll', 'ie', 'x', 'r', 'Ã¯', ',', 'Ġd', 'so', 'll', 'ie', 'Ġts', 'ang', 'ax', 'r', 'Ã¯', 'Ġnu', 'Ġt', 'ing', 'ie', 'Ġd', 'su', 'a', 'Ġni', 'Ġd', 'so', 'll', 'ie', 'x', 'ru', 'Ã«', 'Ġx', 'ad', 'Ã«', 'Ġn', 'da', 'Ġni', 'Ġd', 'so'] ...`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 48 tokens, round-trip ✅
- ids: `[53, 5660, 13, 25227, 747, 327, 81, 38672, 11, 11729, 980, 648, 10814, 526, 710, 81, 38672, 11148, 43327, 648, 11729, 4381, 13080, 11729, 337, 747, 327, 2739, 12456, 865, 329, 12456, 15953, 64, 13080, 11729, 980, 648, 13080, 44120] ...`
- tokens: `['V', 'II', '.', ' Dol', 'li', 'ex', 'r', 'ï', ',', ' ds', 'oll', 'ie', ' ts', 'ang', 'ax', 'r', 'ï', ' nu', ' ting', 'ie', ' ds', 'ua', ' ni', ' ds', 'ol', 'li', 'ex', 'ru', 'ë', ' x', 'ad', 'ë', ' nd', 'a', ' ni', ' ds', 'oll', 'ie', ' ni', ' dug'] ...`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

**GPT-4o / GPT-5.x (o200k_base)** — 43 tokens, round-trip ✅
- ids: `[151886, 13, 57139, 33164, 81, 9954, 11, 22924, 1176, 396, 6601, 516, 1362, 81, 9954, 4120, 20382, 396, 22924, 2425, 2565, 22924, 1176, 33164, 1942, 1730, 1215, 324, 1730, 162615, 2565, 22924, 1176, 396, 2565, 49899, 33164, 81, 9954, 1215] ...`
- tokens: `['VII', '.', ' Doll', 'iex', 'r', 'ï', ',', ' ds', 'oll', 'ie', ' ts', 'ang', 'ax', 'r', 'ï', ' nu', ' ting', 'ie', ' ds', 'ua', ' ni', ' ds', 'oll', 'iex', 'ru', 'ë', ' x', 'ad', 'ë', ' nda', ' ni', ' ds', 'oll', 'ie', ' ni', ' dug', 'iex', 'r', 'ï', ' x'] ...`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

**Gemma 4** — 45 tokens, round-trip ✅
- ids: `[49386, 236761, 43965, 65780, 236750, 238527, 236764, 31806, 2879, 703, 24696, 698, 1124, 236750, 238527, 6713, 19457, 703, 513, 2914, 236746, 4962, 31806, 2879, 65780, 816, 237542, 1123, 553, 237542, 19783, 236746, 4962, 31806, 2879, 703, 4962, 37082, 65780, 236750] ...`
- tokens: `['VII', '.', '▁Doll', 'iex', 'r', 'ï', ',', '▁ds', 'oll', 'ie', '▁ts', 'ang', 'ax', 'r', 'ï', '▁nu', '▁ting', 'ie', '▁d', 'su', 'a', '▁ni', '▁ds', 'oll', 'iex', 'ru', 'ë', '▁x', 'ad', 'ë', '▁nd', 'a', '▁ni', '▁ds', 'oll', 'ie', '▁ni', '▁dug', 'iex', 'r'] ...`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[83015, 26, 35000, 389, 68266, 14323, 24, 21470, 925, 389, 15588, 482, 842, 94, 14323, 3884, 17068, 389, 21470, 2563, 5737, 21470, 925, 105621, 1441, 1207, 831, 331, 1207, 307, 2382, 5737, 21470, 925, 389, 5737, 62634, 389, 68266, 14323] ...`
- tokens: `['VII', '.', 'ĠDoll', 'ie', 'xr', 'Ã¯', ',', 'Ġds', 'oll', 'ie', 'Ġts', 'ang', 'ax', 'r', 'Ã¯', 'Ġnu', 'Ġting', 'ie', 'Ġds', 'ua', 'Ġni', 'Ġds', 'oll', 'iex', 'ru', 'Ã«', 'Ġx', 'ad', 'Ã«', 'Ġn', 'da', 'Ġni', 'Ġds', 'oll', 'ie', 'Ġni', 'Ġdug', 'ie', 'xr', 'Ã¯'] ...`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

**Mistral Large 3** — 42 tokens, round-trip ❌
- ids: `[56679, 5226, 1932, 1386, 1120, 1114, 1239, 1044, 15988, 1932, 76346, 1533, 2753, 1114, 1239, 25244, 1302, 76675, 6446, 4807, 1932, 1386, 1120, 1649, 1235, 1120, 1332, 1235, 1298, 1271, 4807, 1932, 1997, 1327, 1936, 1386, 1120, 1114, 1239, 1120] ...`
- tokens: `['VII', '.D', 'oll', 'ie', 'x', 'r', 'ï', ',', 'ds', 'oll', 'iets', 'ang', 'ax', 'r', 'ï', 'nut', 'ing', 'ieds', 'uan', 'ids', 'oll', 'ie', 'x', 'ru', 'ë', 'x', 'ad', 'ë', 'nd', 'an', 'ids', 'oll', 'ien', 'id', 'ug', 'ie', 'x', 'r', 'ï', 'x'] ...`
- decoded: `VII.Dolliexrï,dsollietsangaxrïnutingiedsuanidsolliexruëxadëndanidsollienidugiexrïxä,`

**Qwen3.8** — 47 tokens, round-trip ✅
- ids: `[231194, 13, 23483, 719, 325, 81, 36328, 11, 11143, 935, 627, 10277, 512, 686, 81, 36328, 10589, 40826, 627, 11143, 4144, 12421, 11143, 335, 719, 325, 2585, 11831, 830, 327, 11831, 15124, 64, 12421, 11143, 935, 627, 12421, 41600, 72] ...`
- tokens: `['VII', '.', 'ĠDol', 'li', 'ex', 'r', 'Ã¯', ',', 'Ġds', 'oll', 'ie', 'Ġts', 'ang', 'ax', 'r', 'Ã¯', 'Ġnu', 'Ġting', 'ie', 'Ġds', 'ua', 'Ġni', 'Ġds', 'ol', 'li', 'ex', 'ru', 'Ã«', 'Ġx', 'ad', 'Ã«', 'Ġnd', 'a', 'Ġni', 'Ġds', 'oll', 'ie', 'Ġni', 'Ġdug', 'i'] ...`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

**DeepSeek-V4-Flash** — 47 tokens, round-trip ✅
- ids: `[70000, 16, 49047, 500, 90, 84, 16709, 14, 47502, 967, 500, 30060, 555, 1325, 84, 16709, 12949, 26206, 500, 47502, 5207, 6157, 47502, 967, 500, 90, 727, 11241, 1527, 360, 11241, 39350, 67, 6157, 47502, 967, 500, 6157, 45557, 500] ...`
- tokens: `['VII', '.', 'ĠDoll', 'ie', 'x', 'r', 'Ã¯', ',', 'Ġds', 'oll', 'ie', 'Ġts', 'ang', 'ax', 'r', 'Ã¯', 'Ġnu', 'Ġting', 'ie', 'Ġds', 'ua', 'Ġni', 'Ġds', 'oll', 'ie', 'x', 'ru', 'Ã«', 'Ġx', 'ad', 'Ã«', 'Ġnd', 'a', 'Ġni', 'Ġds', 'oll', 'ie', 'Ġni', 'Ġdug', 'ie'] ...`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

**GLM-5.2** — 48 tokens, round-trip ✅
- ids: `[53, 5543, 13, 24175, 742, 327, 81, 37377, 11, 11467, 965, 645, 10586, 524, 706, 81, 37377, 10903, 41986, 645, 11467, 4284, 12782, 11467, 337, 742, 327, 2672, 12173, 856, 329, 12173, 15569, 64, 12782, 11467, 965, 645, 12782, 42775] ...`
- tokens: `['V', 'II', '.', 'ĠDol', 'li', 'ex', 'r', 'Ã¯', ',', 'Ġds', 'oll', 'ie', 'Ġts', 'ang', 'ax', 'r', 'Ã¯', 'Ġnu', 'Ġting', 'ie', 'Ġds', 'ua', 'Ġni', 'Ġds', 'ol', 'li', 'ex', 'ru', 'Ã«', 'Ġx', 'ad', 'Ã«', 'Ġnd', 'a', 'Ġni', 'Ġds', 'oll', 'ie', 'Ġni', 'Ġdug'] ...`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

**Kimi K2.6** — 48 tokens, round-trip ✅
- ids: `[53, 8104, 13, 49982, 2504, 471, 81, 44187, 11, 26187, 3593, 1010, 15883, 678, 1099, 81, 44187, 25181, 72346, 1010, 26187, 6972, 13126, 26187, 360, 2504, 471, 3574, 7863, 1288, 357, 7863, 19997, 64, 13126, 26187, 3593, 1010, 13126, 71479] ...`
- tokens: `['V', 'II', '.', 'ĠDol', 'li', 'ex', 'r', 'Ã¯', ',', 'Ġds', 'oll', 'ie', 'Ġts', 'ang', 'ax', 'r', 'Ã¯', 'Ġnu', 'Ġting', 'ie', 'Ġds', 'ua', 'Ġni', 'Ġds', 'ol', 'li', 'ex', 'ru', 'Ã«', 'Ġx', 'ad', 'Ã«', 'Ġnd', 'a', 'Ġni', 'Ġds', 'oll', 'ie', 'Ġni', 'Ġdug'] ...`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

**NLLB-200** — 44 tokens, round-trip ❌
- ids: `[56072, 248075, 40663, 2699, 248153, 248067, 248654, 248079, 13, 61227, 2699, 863, 525, 248153, 248067, 248654, 713, 3111, 116, 125182, 253, 158, 13, 61227, 2699, 248153, 560, 248170, 144302, 248170, 2850, 158, 13, 61227, 2699, 158, 12711, 5290, 248067, 248654] ...`
- tokens: `['▁VII', '.', '▁Dol', 'lie', 'x', 'r', 'ï', ',', '▁d', 'sol', 'lie', '▁ts', 'anga', 'x', 'r', 'ï', '▁nu', '▁ting', 'ie', '▁ds', 'ua', '▁ni', '▁d', 'sol', 'lie', 'x', 'ru', 'ë', '▁xad', 'ë', '▁nda', '▁ni', '▁d', 'sol', 'lie', '▁ni', '▁dug', 'iex', 'r', 'ï'] ...`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

**ByT5 (pure byte-level)** — 109 tokens, round-trip ✅
- ids: `[89, 76, 76, 49, 35, 71, 114, 111, 111, 108, 104, 123, 117, 198, 178, 47, 35, 103, 118, 114, 111, 111, 108, 104, 35, 119, 118, 100, 113, 106, 100, 123, 117, 198, 178, 35, 113, 120, 35, 119] ...`
- tokens: `['V', 'I', 'I', '.', ' ', 'D', 'o', 'l', 'l', 'i', 'e', 'x', 'r', 'Ã', '¯', ',', ' ', 'd', 's', 'o', 'l', 'l', 'i', 'e', ' ', 't', 's', 'a', 'n', 'g', 'a', 'x', 'r', 'Ã', '¯', ' ', 'n', 'u', ' ', 't'] ...`
- decoded: `VII. Dolliexrï, dsollie tsangaxrï nu tingie dsua ni dsolliexruë xadë nda ni dsollie ni dugiexrï xä, …`

---
### ctu — Ch'ol, Lakty’añ

**Source text (first 100 chars):**
> Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…

**Tachiwin (ours)** — 37 tokens, round-trip ✅
- ids: `[1544, 674, 838, 32102, 3799, 1294, 1132, 719, 728, 650, 889, 14407, 30487, 859, 649, 7456, 1431, 583, 28100, 14047, 1007, 577, 5392, 1294, 5035, 11967, 578, 1957, 2152, 696, 746, 2206, 35421, 892, 8794, 350, 1506]`
- tokens: `['Ãĳ', 'ax', 'aÃ±', 'ĠaÃ±', 'oÃ±', 'Ġty', 'iĠb', 'ij', 'Ġw', 'ol', 'iĠk', 'majl', 'elĠtyiĠ', 'iy', 'ot', 'yot', 'yĠj', 'un', 'tyik', 'ilĠk', 'pi', 'âĢĻ', 'Ã¤l', 'Ġty', 'iĠkâĢĻ', 'elĠju', 'Ã±', '.ĠK', 'omeĠ', 'ts', 'aâĢĻ', 'ixĠ', 'ujty', 'iĠj', 'iÃ±iĠ', 'e', 'âĢ¦']`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…`

**GPT-2** — 62 tokens, round-trip ✅
- ids: `[127, 239, 897, 64, 12654, 257, 31329, 12654, 1259, 72, 275, 2926, 266, 11106, 10571, 1228, 293, 75, 1259, 72, 1312, 88, 313, 88, 313, 88, 10891, 774, 1134, 346, 479, 14415, 447, 247, 11033, 75, 1259, 72, 479, 447] ...`
- tokens: `['Ã', 'ĳ', 'ax', 'a', 'Ã±', 'Ġa', 'Ã±o', 'Ã±', 'Ġty', 'i', 'Ġb', 'ij', 'Ġw', 'oli', 'Ġkm', 'aj', 'le', 'l', 'Ġty', 'i', 'Ġi', 'y', 'ot', 'y', 'ot', 'y', 'Ġjun', 'ty', 'ik', 'il', 'Ġk', 'pi', 'âĢ', 'Ļ', 'Ã¤', 'l', 'Ġty', 'i', 'Ġk', 'âĢ'] ...`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 52 tokens, round-trip ✅
- ids: `[72454, 710, 33469, 36916, 5771, 13892, 72, 23232, 289, 14559, 13437, 1662, 273, 75, 13892, 72, 51514, 354, 88, 354, 88, 18169, 1919, 1609, 321, 597, 2554, 529, 30902, 13892, 72, 597, 529, 301, 10479, 5771, 13, 735, 638, 259] ...`
- tokens: `['Ñ', 'ax', 'añ', ' año', 'ñ', ' ty', 'i', ' bij', ' w', 'oli', ' km', 'aj', 'le', 'l', ' ty', 'i', ' iy', 'ot', 'y', 'ot', 'y', ' jun', 'ty', 'ik', 'il', ' k', 'pi', '’', 'äl', ' ty', 'i', ' k', '’', 'el', ' ju', 'ñ', '.', ' K', 'ome', ' t'] ...`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…`

**GPT-4o / GPT-5.x (o200k_base)** — 45 tokens, round-trip ✅
- ids: `[37820, 1362, 9782, 14937, 1871, 260, 10246, 4080, 286, 9967, 372, 57674, 40844, 260, 10246, 16626, 79374, 79374, 15138, 1206, 189997, 372, 3455, 438, 7684, 260, 10246, 372, 190669, 6522, 1871, 13, 658, 747, 16992, 438, 1128, 62112, 1206, 72] ...`
- tokens: `['Ñ', 'ax', 'añ', ' año', 'ñ', ' t', 'yi', ' bij', ' w', 'oli', ' k', 'maj', 'lel', ' t', 'yi', ' iy', 'oty', 'oty', ' jun', 'ty', 'ikil', ' k', 'pi', '’', 'äl', ' t', 'yi', ' k', '’el', ' ju', 'ñ', '.', ' K', 'ome', ' tsa', '’', 'ix', ' uj', 'ty', 'i'] ...`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…`

**Gemma 4** — 47 tokens, round-trip ✅
- ids: `[240643, 1124, 19886, 16088, 237168, 11832, 236747, 12663, 515, 8244, 620, 85125, 50276, 11832, 236747, 52085, 58195, 58195, 10857, 1363, 727, 543, 620, 2160, 236858, 12654, 11832, 236747, 620, 236858, 535, 6496, 237168, 236761, 751, 761, 168531, 236858, 1205, 53085] ...`
- tokens: `['Ñ', 'ax', 'añ', '▁año', 'ñ', '▁ty', 'i', '▁bij', '▁w', 'oli', '▁k', 'maj', 'lel', '▁ty', 'i', '▁iy', 'oty', 'oty', '▁jun', 'ty', 'ik', 'il', '▁k', 'pi', '’', 'äl', '▁ty', 'i', '▁k', '’', 'el', '▁ju', 'ñ', '.', '▁K', 'ome', '▁tsa', '’', 'ix', '▁uj'] ...`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…`

**Meta Muse Glimmer** — 47 tokens, round-trip ✅
- ids: `[47377, 842, 10032, 13942, 2261, 9689, 85, 8806, 306, 8122, 4116, 993, 30215, 9689, 85, 32751, 42473, 42473, 17551, 1178, 558, 320, 383, 3113, 524, 8005, 9689, 85, 383, 524, 301, 6604, 2261, 26, 590, 912, 78963, 524, 1057, 47670] ...`
- tokens: `['Ãĳ', 'ax', 'aÃ±', 'ĠaÃ±o', 'Ã±', 'Ġty', 'i', 'Ġbij', 'Ġw', 'oli', 'Ġkm', 'aj', 'lel', 'Ġty', 'i', 'Ġiy', 'oty', 'oty', 'Ġjun', 'ty', 'ik', 'il', 'Ġk', 'pi', 'âĢĻ', 'Ã¤l', 'Ġty', 'i', 'Ġk', 'âĢĻ', 'el', 'Ġju', 'Ã±', '.', 'ĠK', 'ome', 'Ġtsa', 'âĢĻ', 'ix', 'Ġuj'] ...`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…`

**Mistral Large 3** — 41 tokens, round-trip ❌
- ids: `[1209, 2753, 1097, 1241, 1097, 1241, 1111, 1241, 2760, 1612, 2043, 1119, 71838, 123876, 42529, 2760, 4743, 1121, 38346, 1360, 37094, 1384, 2760, 1552, 96839, 3861, 1228, 1108, 2760, 16957, 5517, 1241, 20231, 1313, 3083, 125185, 7657, 2760, 14619, 1241] ...`
- tokens: `['Ñ', 'ax', 'a', 'ñ', 'a', 'ñ', 'o', 'ñ', 'ty', 'ib', 'ij', 'w', 'olik', 'maj', 'lel', 'ty', 'ii', 'y', 'oty', 'ot', 'yj', 'un', 'ty', 'ik', 'ilk', 'pi', 'ä', 'l', 'ty', 'ikel', 'ju', 'ñ', '.K', 'om', 'ets', 'aix', 'uj', 'ty', 'iji', 'ñ'] ...`
- decoded: `Ñaxañañoñtyibijwolikmajleltyiiyotyotyjuntyikilkpiältyikeljuñ.Kometsaixujtyijiñie`

**Qwen3.8** — 49 tokens, round-trip ✅
- ids: `[68933, 686, 31301, 34630, 5476, 13187, 72, 21725, 288, 13817, 12754, 1573, 273, 75, 13187, 72, 48717, 174213, 174213, 17173, 1816, 1524, 319, 580, 2413, 515, 28828, 13187, 72, 580, 515, 300, 9961, 5476, 13, 710, 617, 259, 8808, 515] ...`
- tokens: `['Ãĳ', 'ax', 'aÃ±', 'ĠaÃ±o', 'Ã±', 'Ġty', 'i', 'Ġbij', 'Ġw', 'oli', 'Ġkm', 'aj', 'le', 'l', 'Ġty', 'i', 'Ġiy', 'oty', 'oty', 'Ġjun', 'ty', 'ik', 'il', 'Ġk', 'pi', 'âĢĻ', 'Ã¤l', 'Ġty', 'i', 'Ġk', 'âĢĻ', 'el', 'Ġju', 'Ã±', '.', 'ĠK', 'ome', 'Ġt', 'sa', 'âĢĻ'] ...`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…`

**DeepSeek-V4-Flash** — 50 tokens, round-trip ✅
- ids: `[76589, 1325, 59173, 37262, 5119, 1574, 75, 14761, 281, 11898, 3179, 1587, 89780, 1574, 75, 1008, 91, 68420, 68420, 13793, 1189, 635, 321, 473, 5976, 442, 20768, 1574, 75, 473, 442, 317, 9810, 5119, 16, 657, 661, 259, 12872, 442] ...`
- tokens: `['Ãĳ', 'ax', 'aÃ±', 'ĠaÃ±o', 'Ã±', 'Ġty', 'i', 'Ġbij', 'Ġw', 'oli', 'Ġkm', 'aj', 'lel', 'Ġty', 'i', 'Ġi', 'y', 'oty', 'oty', 'Ġjun', 'ty', 'ik', 'il', 'Ġk', 'pi', 'âĢĻ', 'Ã¤l', 'Ġty', 'i', 'Ġk', 'âĢĻ', 'el', 'Ġju', 'Ã±', '.', 'ĠK', 'ome', 'Ġt', 'sa', 'âĢĻ'] ...`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…`

**GLM-5.2** — 50 tokens, round-trip ✅
- ids: `[70812, 706, 32224, 35637, 5653, 13571, 72, 22365, 289, 14215, 13128, 1630, 273, 75, 13571, 72, 50084, 132452, 132452, 17674, 1881, 1579, 321, 595, 2493, 527, 29687, 13571, 72, 595, 527, 301, 10262, 5653, 13, 730, 635, 259, 9078, 527] ...`
- tokens: `['Ãĳ', 'ax', 'aÃ±', 'ĠaÃ±o', 'Ã±', 'Ġty', 'i', 'Ġbij', 'Ġw', 'oli', 'Ġkm', 'aj', 'le', 'l', 'Ġty', 'i', 'Ġiy', 'oty', 'oty', 'Ġjun', 'ty', 'ik', 'il', 'Ġk', 'pi', 'âĢĻ', 'Ã¤l', 'Ġty', 'i', 'Ġk', 'âĢĻ', 'el', 'Ġju', 'Ã±', '.', 'ĠK', 'ome', 'Ġt', 'sa', 'âĢĻ'] ...`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…`

**Kimi K2.6** — 51 tokens, round-trip ✅
- ids: `[127, 239, 1099, 91997, 137302, 13740, 21403, 72, 58401, 284, 19504, 718, 136506, 281, 75, 21403, 72, 95825, 153591, 153591, 27012, 1276, 2046, 334, 718, 7661, 553, 80736, 21403, 72, 718, 553, 323, 14592, 13740, 13, 1040, 873, 258, 12140] ...`
- tokens: `['Ã', 'ĳ', 'ax', 'aÃ±', 'ĠaÃ±o', 'Ã±', 'Ġty', 'i', 'Ġbij', 'Ġw', 'oli', 'Ġk', 'maj', 'le', 'l', 'Ġty', 'i', 'Ġiy', 'oty', 'oty', 'Ġjun', 'ty', 'ik', 'il', 'Ġk', 'pi', 'âĢĻ', 'Ã¤l', 'Ġty', 'i', 'Ġk', 'âĢĻ', 'el', 'Ġju', 'Ã±', '.', 'ĠK', 'ome', 'Ġt', 'sa'] ...`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…`

**NLLB-200** — 43 tokens, round-trip ❌
- ids: `[157490, 80131, 50492, 248428, 7, 486, 7699, 243761, 8, 186445, 3538, 7, 486, 3192, 13830, 13830, 53436, 37063, 73, 8, 482, 3, 2165, 7, 486, 8, 3, 60, 1185, 248428, 248075, 98, 1219, 2499, 3, 2538, 78, 5718, 486, 850] ...`
- tokens: `['▁Ña', 'xañ', '▁año', 'ñ', '▁t', 'yi', '▁bij', '▁woli', '▁k', 'maj', 'lel', '▁t', 'yi', '▁iy', 'oty', 'oty', '▁junt', 'yik', 'il', '▁k', 'pi', '<unk>', 'äl', '▁t', 'yi', '▁k', '<unk>', 'el', '▁ju', 'ñ', '.', '▁K', 'ome', '▁tsa', '<unk>', 'ix', '▁u', 'jt', 'yi', '▁ji'] ...`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi<unk>äl tyi k<unk>el juñ. Kome tsa<unk>ix …`

**ByT5 (pure byte-level)** — 116 tokens, round-trip ✅
- ids: `[198, 148, 100, 123, 100, 198, 180, 35, 100, 198, 180, 114, 198, 180, 35, 119, 124, 108, 35, 101, 108, 109, 35, 122, 114, 111, 108, 35, 110, 112, 100, 109, 111, 104, 111, 35, 119, 124, 108, 35] ...`
- tokens: `['Ã', '\x91', 'a', 'x', 'a', 'Ã', '±', ' ', 'a', 'Ã', '±', 'o', 'Ã', '±', ' ', 't', 'y', 'i', ' ', 'b', 'i', 'j', ' ', 'w', 'o', 'l', 'i', ' ', 'k', 'm', 'a', 'j', 'l', 'e', 'l', ' ', 't', 'y', 'i', ' '] ...`
- decoded: `Ñaxañ añoñ tyi bij woli kmajlel tyi iyotyoty juntyikil kpi’äl tyi k’el juñ. Kome tsa’ix ujtyi jiñi e…`

---
### chf — Yocot'an

**Source text (first 100 chars):**
> Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…

**Tachiwin (ours)** — 37 tokens, round-trip ✅
- ids: `[14531, 25244, 2569, 25419, 1850, 1274, 8058, 2308, 502, 13065, 649, 591, 3678, 561, 6827, 18301, 884, 650, 4373, 3121, 620, 294, 556, 2398, 5684, 4373, 25244, 7826, 3413, 649, 8645, 3678, 16858, 3413, 795, 15272, 1506]`
- tokens: `['TanĠ', 'uĠnoj', "Ġk'", 'inij', 'Ã©Ġn', 'ajt', 'Ã¬k', 'Ã®', 'Ġ', "uĠk'", 'ot', 'Ã©', 'lob', 'Ġn', 'ukĠ', 'ajĠch', 'Ã³n', 'ol', 'obĠ', 'uĠw', "a'", '-', 'Ã¡', "ts'", 'Ã¬n', 'obĠ', 'uĠnoj', "Ġch'", 'okĠ', 'ot', 'Ã³t', 'lob', "Ġt'", 'okĠ', 'uĠn', 'ojĠk', 'âĢ¦']`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

**GPT-2** — 58 tokens, round-trip ✅
- ids: `[45557, 334, 645, 73, 479, 6, 259, 2926, 2634, 299, 1228, 83, 127, 105, 74, 34803, 334, 479, 6, 313, 2634, 75, 672, 299, 2724, 257, 73, 442, 18840, 349, 672, 334, 2082, 29001, 6557, 912, 6, 127, 105, 34952] ...`
- tokens: `['Tan', 'Ġu', 'Ġno', 'j', 'Ġk', "'", 'in', 'ij', 'Ã©', 'Ġn', 'aj', 't', 'Ã', '¬', 'k', 'Ã®', 'Ġu', 'Ġk', "'", 'ot', 'Ã©', 'l', 'ob', 'Ġn', 'uk', 'Ġa', 'j', 'Ġch', 'Ã³n', 'ol', 'ob', 'Ġu', 'Ġwa', "'-", 'Ã¡', 'ts', "'", 'Ã', '¬', 'nob'] ...`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 51 tokens, round-trip ✅
- ids: `[77197, 577, 912, 73, 597, 52152, 3251, 978, 30274, 83, 24439, 74, 25108, 577, 597, 6, 354, 978, 1718, 308, 3178, 26514, 523, 3244, 337, 677, 577, 10667, 25279, 1995, 2641, 6, 24439, 56123, 577, 912, 73, 523, 6, 564] ...`
- tokens: `['Tan', ' u', ' no', 'j', ' k', "'in", 'ij', 'é', ' naj', 't', 'ì', 'k', 'î', ' u', ' k', "'", 'ot', 'é', 'lob', ' n', 'uk', ' aj', ' ch', 'ón', 'ol', 'ob', ' u', ' wa', "'-", 'á', 'ts', "'", 'ì', 'nob', ' u', ' no', 'j', ' ch', "'", 'ok'] ...`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

**GPT-4o / GPT-5.x (o200k_base)** — 46 tokens, round-trip ✅
- ids: `[80114, 337, 124930, 372, 17942, 681, 377, 12023, 83, 3790, 74, 2687, 337, 372, 6, 346, 6778, 630, 33629, 7261, 549, 5253, 340, 630, 337, 3123, 44302, 449, 1561, 6, 59630, 630, 337, 124930, 549, 106051, 5806, 531, 15894, 630] ...`
- tokens: `['Tan', ' u', ' noj', ' k', "'in", 'ij', 'é', ' naj', 't', 'ì', 'k', 'î', ' u', ' k', "'", 'ot', 'él', 'ob', ' nuk', ' aj', ' ch', 'ón', 'ol', 'ob', ' u', ' wa', "'-", 'á', 'ts', "'", 'ìn', 'ob', ' u', ' noj', ' ch', "'ok", ' ot', 'ó', 'tl', 'ob'] ...`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

**Gemma 4** — 51 tokens, round-trip ✅
- ids: `[58341, 559, 951, 236804, 620, 236789, 495, 1636, 236859, 13230, 236745, 237241, 236767, 237411, 559, 620, 236789, 557, 236859, 7207, 82945, 10377, 677, 1284, 551, 982, 559, 6153, 21517, 236898, 1412, 236789, 40178, 982, 559, 951, 236804, 677, 236789, 680] ...`
- tokens: `['Tan', '▁u', '▁no', 'j', '▁k', "'", 'in', 'ij', 'é', '▁naj', 't', 'ì', 'k', 'î', '▁u', '▁k', "'", 'ot', 'é', 'lob', '▁nuk', '▁aj', '▁ch', 'ón', 'ol', 'ob', '▁u', '▁wa', "'-", 'á', 'ts', "'", 'ìn', 'ob', '▁u', '▁no', 'j', '▁ch', "'", 'ok'] ...`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

**Meta Muse Glimmer** — 51 tokens, round-trip ✅
- ids: `[84245, 1093, 916, 86, 383, 14118, 1170, 397, 9951, 96, 2077, 87, 7032, 1093, 383, 19, 359, 6769, 619, 29335, 8396, 522, 4786, 337, 619, 1093, 6635, 39819, 463, 1420, 19, 21695, 619, 1093, 916, 86, 522, 19, 599, 4995] ...`
- tokens: `['Tan', 'Ġu', 'Ġno', 'j', 'Ġk', "'in", 'ij', 'Ã©', 'Ġnaj', 't', 'Ã¬', 'k', 'Ã®', 'Ġu', 'Ġk', "'", 'ot', 'Ã©l', 'ob', 'Ġnuk', 'Ġaj', 'Ġch', 'Ã³n', 'ol', 'ob', 'Ġu', 'Ġwa', "'-", 'Ã¡', 'ts', "'", 'Ã¬n', 'ob', 'Ġu', 'Ġno', 'j', 'Ġch', "'", 'ok', 'Ġot'] ...`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

**Mistral Large 3** — 49 tokens, round-trip ❌
- ids: `[101440, 1384, 3659, 1107, 7564, 2043, 1233, 1110, 74165, 1236, 1107, 1238, 2699, 1039, 1360, 1233, 1108, 1724, 1110, 2699, 2146, 1331, 1243, 1110, 1336, 110323, 4761, 29208, 1225, 2392, 1039, 1236, 1110, 1724, 1384, 3659, 1331, 1039, 1662, 1360] ...`
- tokens: `['Tan', 'un', 'oj', 'k', "'in", 'ij', 'é', 'n', 'ajt', 'ì', 'k', 'î', 'uk', "'", 'ot', 'é', 'l', 'ob', 'n', 'uk', 'aj', 'ch', 'ó', 'n', 'ol', 'obu', 'wa', "'-", 'á', 'ts', "'", 'ì', 'n', 'ob', 'un', 'oj', 'ch', "'", 'ok', 'ot'] ...`
- decoded: `Tanunojk'inijénajtìkîuk'otélobnukajchónolobuwa'-áts'ìnobunojch'okotótlobt'okunojk`

**Qwen3.8** — 50 tokens, round-trip ✅
- ids: `[73492, 560, 874, 73, 580, 49333, 3071, 933, 28220, 83, 22796, 74, 23381, 560, 580, 6, 349, 933, 1625, 178889, 24632, 509, 3064, 335, 656, 560, 10138, 23531, 1886, 2491, 6, 22796, 53174, 560, 874, 73, 509, 6, 547, 13742] ...`
- tokens: `['Tan', 'Ġu', 'Ġno', 'j', 'Ġk', "'in", 'ij', 'Ã©', 'Ġnaj', 't', 'Ã¬', 'k', 'Ã®', 'Ġu', 'Ġk', "'", 'ot', 'Ã©', 'lob', 'Ġnuk', 'Ġaj', 'Ġch', 'Ã³n', 'ol', 'ob', 'Ġu', 'Ġwa', "'-", 'Ã¡', 'ts', "'", 'Ã¬', 'nob', 'Ġu', 'Ġno', 'j', 'Ġch', "'", 'ok', 'Ġot'] ...`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

**DeepSeek-V4-Flash** — 52 tokens, round-trip ✅
- ids: `[80781, 549, 1119, 76, 473, 35072, 2047, 619, 21095, 86, 10910, 77, 11462, 549, 473, 9, 347, 12436, 924, 313, 2104, 35255, 537, 2320, 331, 924, 549, 8054, 47031, 973, 1648, 9, 75620, 924, 549, 1119, 76, 537, 9, 633] ...`
- tokens: `['Tan', 'Ġu', 'Ġno', 'j', 'Ġk', "'in", 'ij', 'Ã©', 'Ġnaj', 't', 'Ã¬', 'k', 'Ã®', 'Ġu', 'Ġk', "'", 'ot', 'Ã©l', 'ob', 'Ġn', 'uk', 'Ġaj', 'Ġch', 'Ã³n', 'ol', 'ob', 'Ġu', 'Ġwa', "'-", 'Ã¡', 'ts', "'", 'Ã¬n', 'ob', 'Ġu', 'Ġno', 'j', 'Ġch', "'", 'ok'] ...`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

**GLM-5.2** — 51 tokens, round-trip ✅
- ids: `[75491, 575, 902, 73, 595, 50717, 3172, 963, 29067, 83, 23466, 74, 24069, 575, 595, 6, 354, 963, 1684, 308, 3101, 25359, 521, 3165, 337, 674, 575, 10445, 24224, 1953, 2576, 6, 23466, 54654, 575, 902, 73, 521, 6, 562] ...`
- tokens: `['Tan', 'Ġu', 'Ġno', 'j', 'Ġk', "'in", 'ij', 'Ã©', 'Ġnaj', 't', 'Ã¬', 'k', 'Ã®', 'Ġu', 'Ġk', "'", 'ot', 'Ã©', 'lob', 'Ġn', 'uk', 'Ġaj', 'Ġch', 'Ã³n', 'ol', 'ob', 'Ġu', 'Ġwa', "'-", 'Ã¡', 'ts', "'", 'Ã¬', 'nob', 'Ġu', 'Ġno', 'j', 'Ġch', "'", 'ok'] ...`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

**Kimi K2.6** — 50 tokens, round-trip ✅
- ids: `[120418, 389, 1495, 73, 718, 85519, 3694, 1941, 57827, 83, 25153, 74, 18349, 389, 718, 6, 366, 1941, 2429, 128843, 32475, 650, 20693, 360, 1031, 389, 15655, 72955, 3187, 1891, 6, 25153, 64561, 389, 1495, 73, 650, 6, 687, 31715] ...`
- tokens: `['Tan', 'Ġu', 'Ġno', 'j', 'Ġk', "'in", 'ij', 'Ã©', 'Ġnaj', 't', 'Ã¬', 'k', 'Ã®', 'Ġu', 'Ġk', "'", 'ot', 'Ã©', 'lob', 'Ġnuk', 'Ġaj', 'Ġch', 'Ã³n', 'ol', 'ob', 'Ġu', 'Ġwa', "'-", 'Ã¡', 'ts', "'", 'Ã¬', 'nob', 'Ġu', 'Ġno', 'j', 'Ġch', "'", 'ok', 'Ġot'] ...`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

**NLLB-200** — 44 tokens, round-trip ❌
- ids: `[9753, 78, 84546, 8, 248116, 294, 30418, 3925, 56936, 153086, 78, 8, 248116, 124, 3576, 267, 4019, 2612, 228, 611, 128608, 78, 200, 15463, 248140, 468, 248116, 5360, 267, 78, 84546, 228, 248116, 91, 2036, 14307, 25500, 7, 248116, 91] ...`
- tokens: `['▁Tan', '▁u', '▁noj', '▁k', "'", 'ini', 'jé', '▁naj', 'tì', 'kî', '▁u', '▁k', "'", 'ot', 'él', 'ob', '▁nuk', '▁aj', '▁ch', 'ón', 'olob', '▁u', '▁wa', "'-", 'á', 'ts', "'", 'ìn', 'ob', '▁u', '▁noj', '▁ch', "'", 'ok', '▁ot', 'ót', 'lob', '▁t', "'", 'ok'] ...`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

**ByT5 (pure byte-level)** — 111 tokens, round-trip ✅
- ids: `[87, 100, 113, 35, 120, 35, 113, 114, 109, 35, 110, 42, 108, 113, 108, 109, 198, 172, 35, 113, 100, 109, 119, 198, 175, 110, 198, 177, 35, 120, 35, 110, 42, 114, 119, 198, 172, 111, 114, 101] ...`
- tokens: `['T', 'a', 'n', ' ', 'u', ' ', 'n', 'o', 'j', ' ', 'k', "'", 'i', 'n', 'i', 'j', 'Ã', '©', ' ', 'n', 'a', 'j', 't', 'Ã', '¬', 'k', 'Ã', '®', ' ', 'u', ' ', 'k', "'", 'o', 't', 'Ã', '©', 'l', 'o', 'b'] ...`
- decoded: `Tan u noj k'inijé najtìkî u k'otélob nuk aj chónolob u wa'-áts'ìnob u noj ch'ok otótlob t'ok u noj k…`

---
### cac — Koti'

**Source text (first 100 chars):**
> Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…

**Tachiwin (ours)** — 37 tokens, round-trip ✅
- ids: `[338, 4100, 2442, 1107, 25033, 829, 568, 38783, 2273, 2288, 4270, 20983, 35667, 20983, 27767, 604, 4270, 553, 583, 6431, 10999, 598, 11523, 616, 1046, 939, 650, 4669, 714, 5273, 804, 338, 984, 577, 7811, 550, 1506]`
- tokens: `['Y', 'ikĠ', 'olĠ', 'och', 'ĠtâĢĻ', 'aĠy', 'el', 'alĠjunĠ', 'sy', 'alĠs', 'bâĢĻ', 'abâĢĻ', 'elĠskâĢĻ', 'abâĢĻ', 'Ġyik', 'Ġs', 'bâĢĻ', 'al', 'un', 'hil', 'ĠyoâĢĻ', 'il', 'Ġwin', 'ak', 'ĠS', 'tz', 'ol', 'alil', 'Ġch', 'âĢĻan', 'hĠ', 'Y', 'ib', 'âĢĻ', 'alĠS', 'ch', 'âĢ¦']`
- decoded: `Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…`

**GPT-2** — 62 tokens, round-trip ✅
- ids: `[56, 1134, 25776, 267, 354, 256, 447, 247, 64, 331, 417, 282, 10891, 827, 282, 264, 65, 447, 247, 397, 447, 247, 417, 1341, 447, 247, 397, 447, 247, 331, 1134, 264, 65, 447, 247, 282, 403, 71, 346, 27406] ...`
- tokens: `['Y', 'ik', 'Ġol', 'Ġo', 'ch', 'Ġt', 'âĢ', 'Ļ', 'a', 'Ġy', 'el', 'al', 'Ġjun', 'Ġsy', 'al', 'Ġs', 'b', 'âĢ', 'Ļ', 'ab', 'âĢ', 'Ļ', 'el', 'Ġsk', 'âĢ', 'Ļ', 'ab', 'âĢ', 'Ļ', 'Ġy', 'ik', 'Ġs', 'b', 'âĢ', 'Ļ', 'al', 'un', 'h', 'il', 'Ġyo'] ...`
- decoded: `Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 46 tokens, round-trip ✅
- ids: `[56, 1609, 8492, 12218, 259, 40753, 379, 301, 278, 18169, 6705, 278, 8057, 529, 370, 529, 301, 1940, 529, 370, 529, 379, 1609, 8057, 529, 278, 359, 76423, 30596, 44996, 3243, 587, 800, 89, 337, 278, 321, 523, 529, 29024] ...`
- tokens: `['Y', 'ik', ' ol', ' och', ' t', '’a', ' y', 'el', 'al', ' jun', ' sy', 'al', ' sb', '’', 'ab', '’', 'el', ' sk', '’', 'ab', '’', ' y', 'ik', ' sb', '’', 'al', 'un', 'hil', ' yo', '’il', ' win', 'ak', ' St', 'z', 'ol', 'al', 'il', ' ch', '’', 'anh'] ...`
- decoded: `Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…`

**GPT-4o / GPT-5.x (o200k_base)** — 40 tokens, round-trip ✅
- ids: `[56, 507, 3465, 4698, 260, 11401, 342, 296, 280, 15138, 6157, 280, 12170, 22068, 190669, 1705, 22068, 438, 342, 507, 12170, 45224, 373, 38241, 7243, 14828, 4449, 422, 901, 154235, 280, 311, 549, 438, 12569, 865, 526, 45224, 2672, 1131]`
- tokens: `['Y', 'ik', ' ol', ' och', ' t', '’a', ' y', 'el', 'al', ' jun', ' sy', 'al', ' sb', '’ab', '’el', ' sk', '’ab', '’', ' y', 'ik', ' sb', '’al', 'un', 'hil', ' yo', '’il', ' win', 'ak', ' St', 'zol', 'al', 'il', ' ch', '’', 'anh', ' Y', 'ib', '’al', ' Sch', '…']`
- decoded: `Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…`

**Gemma 4** — 47 tokens, round-trip ✅
- ids: `[236874, 727, 4276, 6871, 494, 236858, 236746, 570, 535, 514, 10857, 4587, 514, 29165, 236858, 596, 236858, 535, 1566, 236858, 596, 236858, 570, 727, 29165, 236858, 514, 602, 47425, 12385, 236858, 543, 3345, 628, 842, 132132, 514, 543, 677, 236858] ...`
- tokens: `['Y', 'ik', '▁ol', '▁och', '▁t', '’', 'a', '▁y', 'el', 'al', '▁jun', '▁sy', 'al', '▁sb', '’', 'ab', '’', 'el', '▁sk', '’', 'ab', '’', '▁y', 'ik', '▁sb', '’', 'al', 'un', 'hil', '▁yo', '’', 'il', '▁win', 'ak', '▁St', 'zol', 'al', 'il', '▁ch', '’'] ...`
- decoded: `Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…`

**Meta Muse Glimmer** — 41 tokens, round-trip ✅
- ids: `[69, 558, 2755, 4141, 260, 14258, 386, 301, 278, 17551, 10342, 278, 15977, 44853, 524, 301, 2054, 44853, 524, 386, 558, 15977, 39523, 309, 36509, 18686, 14472, 7062, 447, 861, 109427, 278, 320, 522, 524, 4966, 939, 609, 39523, 2919] ...`
- tokens: `['Y', 'ik', 'Ġol', 'Ġoch', 'Ġt', 'âĢĻa', 'Ġy', 'el', 'al', 'Ġjun', 'Ġsy', 'al', 'Ġsb', 'âĢĻab', 'âĢĻ', 'el', 'Ġsk', 'âĢĻab', 'âĢĻ', 'Ġy', 'ik', 'Ġsb', 'âĢĻal', 'un', 'hil', 'Ġyo', 'âĢĻil', 'Ġwin', 'ak', 'ĠSt', 'zol', 'al', 'il', 'Ġch', 'âĢĻ', 'anh', 'ĠY', 'ib', 'âĢĻal', 'ĠSch'] ...`
- decoded: `Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…`

**Mistral Large 3** — 33 tokens, round-trip ❌
- ids: `[1089, 1552, 1336, 82857, 1417, 1299, 1279, 1106, 6679, 1121, 2364, 1098, 20204, 1107, 11711, 24797, 7903, 1384, 1104, 4110, 1111, 1318, 10232, 1489, 1989, 66740, 1279, 1318, 4792, 1104, 1089, 60089, 21254]`
- tokens: `['Y', 'ik', 'ol', 'ocht', 'ay', 'el', 'al', 'j', 'uns', 'y', 'als', 'b', 'abels', 'k', 'aby', 'iks', 'bal', 'un', 'h', 'ily', 'o', 'il', 'win', 'ak', 'St', 'zol', 'al', 'il', 'chan', 'h', 'Y', 'ibal', 'Sch']`
- decoded: `YikolochtayelaljunsyalsbabelskabyiksbalunhilyoilwinakStzolalilchanhYibalSch`

**Qwen3.8** — 45 tokens, round-trip ✅
- ids: `[56, 1524, 8069, 11613, 259, 38341, 374, 300, 278, 17173, 6361, 278, 7649, 515, 365, 515, 300, 1836, 515, 365, 515, 374, 1524, 7649, 515, 278, 354, 72755, 28534, 42444, 3063, 570, 769, 234956, 278, 319, 509, 515, 27018, 783] ...`
- tokens: `['Y', 'ik', 'Ġol', 'Ġoch', 'Ġt', 'âĢĻa', 'Ġy', 'el', 'al', 'Ġjun', 'Ġsy', 'al', 'Ġsb', 'âĢĻ', 'ab', 'âĢĻ', 'el', 'Ġsk', 'âĢĻ', 'ab', 'âĢĻ', 'Ġy', 'ik', 'Ġsb', 'âĢĻ', 'al', 'un', 'hil', 'Ġyo', 'âĢĻil', 'Ġwin', 'ak', 'ĠSt', 'zol', 'al', 'il', 'Ġch', 'âĢĻ', 'anh', 'ĠY'] ...`
- decoded: `Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…`

**DeepSeek-V4-Flash** — 48 tokens, round-trip ✅
- ids: `[59, 635, 12090, 10835, 259, 442, 67, 383, 317, 282, 13793, 4615, 282, 32664, 442, 425, 442, 317, 1881, 442, 425, 442, 383, 635, 32664, 442, 282, 371, 63518, 48748, 442, 321, 5645, 480, 774, 92, 331, 282, 321, 537] ...`
- tokens: `['Y', 'ik', 'Ġol', 'Ġoch', 'Ġt', 'âĢĻ', 'a', 'Ġy', 'el', 'al', 'Ġjun', 'Ġsy', 'al', 'Ġsb', 'âĢĻ', 'ab', 'âĢĻ', 'el', 'Ġsk', 'âĢĻ', 'ab', 'âĢĻ', 'Ġy', 'ik', 'Ġsb', 'âĢĻ', 'al', 'un', 'hil', 'Ġyo', 'âĢĻ', 'il', 'Ġwin', 'ak', 'ĠSt', 'z', 'ol', 'al', 'il', 'Ġch'] ...`
- decoded: `Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…`

**GLM-5.2** — 46 tokens, round-trip ✅
- ids: `[56, 1579, 8327, 11946, 259, 39438, 379, 301, 278, 17674, 6568, 278, 7898, 527, 370, 527, 301, 1901, 527, 370, 527, 379, 1579, 7898, 527, 278, 359, 74728, 29385, 43645, 3164, 585, 794, 89, 337, 278, 321, 521, 527, 27829] ...`
- tokens: `['Y', 'ik', 'Ġol', 'Ġoch', 'Ġt', 'âĢĻa', 'Ġy', 'el', 'al', 'Ġjun', 'Ġsy', 'al', 'Ġsb', 'âĢĻ', 'ab', 'âĢĻ', 'el', 'Ġsk', 'âĢĻ', 'ab', 'âĢĻ', 'Ġy', 'ik', 'Ġsb', 'âĢĻ', 'al', 'un', 'hil', 'Ġyo', 'âĢĻil', 'Ġwin', 'ak', 'ĠSt', 'z', 'ol', 'al', 'il', 'Ġch', 'âĢĻ', 'anh'] ...`
- decoded: `Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…`

**Kimi K2.6** — 47 tokens, round-trip ✅
- ids: `[56, 2046, 11042, 40501, 258, 161537, 364, 323, 283, 27012, 14135, 283, 15905, 553, 424, 553, 323, 2468, 553, 424, 553, 364, 2046, 15905, 553, 283, 445, 101042, 35064, 553, 334, 4870, 732, 1230, 89, 360, 283, 334, 650, 553] ...`
- tokens: `['Y', 'ik', 'Ġol', 'Ġoch', 'Ġt', 'âĢĻa', 'Ġy', 'el', 'al', 'Ġjun', 'Ġsy', 'al', 'Ġsb', 'âĢĻ', 'ab', 'âĢĻ', 'el', 'Ġsk', 'âĢĻ', 'ab', 'âĢĻ', 'Ġy', 'ik', 'Ġsb', 'âĢĻ', 'al', 'un', 'hil', 'Ġyo', 'âĢĻ', 'il', 'Ġwin', 'ak', 'ĠSt', 'z', 'ol', 'al', 'il', 'Ġch', 'âĢĻ'] ...`
- decoded: `Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…`

**NLLB-200** — 42 tokens, round-trip ❌
- ids: `[179441, 431, 1778, 7, 3, 248060, 367, 5977, 70676, 1265, 41, 118604, 3, 476, 3, 60, 715, 3, 476, 3, 28092, 118604, 3, 201321, 5660, 533, 3, 73, 13709, 31, 1667, 64695, 10212, 228, 3, 18720, 198, 421, 3, 41] ...`
- tokens: `['▁Yik', '▁ol', '▁och', '▁t', '<unk>', 'a', '▁ye', 'lal', '▁jun', '▁sy', 'al', '▁sb', '<unk>', 'ab', '<unk>', 'el', '▁sk', '<unk>', 'ab', '<unk>', '▁yik', '▁sb', '<unk>', 'alun', 'hil', '▁yo', '<unk>', 'il', '▁win', 'ak', '▁St', 'zola', 'lil', '▁ch', '<unk>', 'anh', '▁Y', 'ib', '<unk>', 'al'] ...`
- decoded: `Yik ol och t<unk>a yelal jun syal sb<unk>ab<unk>el sk<unk>ab<unk> yik sb<unk>alunhil yo<unk>il winak…`

**ByT5 (pure byte-level)** — 121 tokens, round-trip ✅
- ids: `[92, 108, 110, 35, 114, 111, 35, 114, 102, 107, 35, 119, 229, 131, 156, 100, 35, 124, 104, 111, 100, 111, 35, 109, 120, 113, 35, 118, 124, 100, 111, 35, 118, 101, 229, 131, 156, 100, 101, 229] ...`
- tokens: `['Y', 'i', 'k', ' ', 'o', 'l', ' ', 'o', 'c', 'h', ' ', 't', 'â', '\x80', '\x99', 'a', ' ', 'y', 'e', 'l', 'a', 'l', ' ', 'j', 'u', 'n', ' ', 's', 'y', 'a', 'l', ' ', 's', 'b', 'â', '\x80', '\x99', 'a', 'b', 'â'] ...`
- decoded: `Yik ol och t’a yelal jun syal sb’ab’el sk’ab’ yik sb’alunhil yo’il winak Stzolalil ch’anh Yib’al Sch…`

---
### crn — Naáyeri Nyuuca

**Source text (first 100 chars):**
> Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…

**Tachiwin (ours)** — 42 tokens, round-trip ✅
- ids: `[314, 2652, 728, 1408, 648, 1352, 824, 59022, 8341, 2652, 358, 1138, 1408, 620, 570, 46259, 824, 7494, 827, 559, 1024, 942, 314, 1622, 10155, 1408, 648, 1352, 824, 1062, 2614, 568, 4558, 2685, 358, 44993, 960, 570, 824, 2217] ...`
- tokens: `['A', "ya'", 'Ġw', 'aty', 'ej', 'beĠ', 'Ã¬', 'ĠAntoni', 'o.ĠA', "ya'", 'm', 'aĠw', 'aty', "a'", 'uĠ', 'Ã¬Ġch', 'Ã¬', 'pil', "i'", '.Ġ', '11', '8Ġ', 'A', 'mÃ¡', "'Ġw", 'aty', 'ej', 'beĠ', 'Ã¬', 'ĠA', 'nj', 'el', 'a.ĠA', "ma'", 'm', 'aĠwat', 'ya', 'uĠ', 'Ã¬', 'Ġtu'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

**GPT-2** — 53 tokens, round-trip ✅
- ids: `[32, 3972, 6, 4383, 5948, 73, 1350, 6184, 105, 11366, 13, 317, 3972, 1101, 64, 4383, 3972, 6, 84, 6184, 105, 442, 127, 105, 79, 2403, 4458, 19035, 1703, 6557, 6, 4383, 5948, 73, 1350, 6184, 105, 1052, 73, 10304] ...`
- tokens: `['A', 'ya', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ', '¬', 'ĠAntonio', '.', 'ĠA', 'ya', "'m", 'a', 'Ġwat', 'ya', "'", 'u', 'ĠÃ', '¬', 'Ġch', 'Ã', '¬', 'p', 'ili', "'.", 'Ġ118', 'ĠAm', 'Ã¡', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ', '¬', 'ĠAn', 'j', 'ela'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 52 tokens, round-trip ✅
- ids: `[32, 7911, 6, 30125, 9188, 73, 1395, 1717, 105, 23245, 13, 362, 7911, 2846, 64, 30125, 7911, 92704, 1717, 105, 523, 24439, 79, 4008, 4527, 220, 8899, 3383, 1995, 6, 30125, 9188, 73, 1395, 1717, 105, 1556, 73, 8458, 13] ...`
- tokens: `['A', 'ya', "'", ' wat', 'ye', 'j', 'be', ' �', '�', ' Antonio', '.', ' A', 'ya', "'m", 'a', ' wat', 'ya', "'u", ' �', '�', ' ch', 'ì', 'p', 'ili', "'.", ' ', '118', ' Am', 'á', "'", ' wat', 'ye', 'j', 'be', ' �', '�', ' An', 'j', 'ela', '.'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

**GPT-4o / GPT-5.x (o200k_base)** — 43 tokens, round-trip ✅
- ids: `[188514, 6, 4737, 2422, 73, 1464, 50646, 29773, 13, 174143, 11146, 64, 4737, 2090, 47027, 50646, 31996, 79, 2751, 6120, 220, 14642, 4820, 449, 6, 4737, 2422, 73, 1464, 50646, 1689, 180286, 13, 62024, 11146, 64, 4737, 88, 753, 50646] ...`
- tokens: `['Aya', "'", ' wat', 'ye', 'j', 'be', ' ì', ' Antonio', '.', ' Aya', "'m", 'a', ' wat', 'ya', "'u", ' ì', ' chì', 'p', 'ili', "'.", ' ', '118', ' Am', 'á', "'", ' wat', 'ye', 'j', 'be', ' ì', ' An', 'jela', '.', ' Ama', "'m", 'a', ' wat', 'y', 'au', ' ì'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

**Gemma 4** — 47 tokens, round-trip ✅
- ids: `[236776, 2373, 236789, 6696, 3177, 236804, 1553, 141622, 22982, 236761, 126498, 236789, 841, 6696, 2373, 236789, 236756, 141622, 101058, 236758, 2520, 6748, 236743, 236770, 236770, 236828, 3013, 236898, 236789, 6696, 3177, 236804, 1553, 141622, 1455, 160562, 236761, 57618, 236789, 841] ...`
- tokens: `['A', 'ya', "'", '▁wat', 'ye', 'j', 'be', '▁ì', '▁Antonio', '.', '▁Aya', "'", 'ma', '▁wat', 'ya', "'", 'u', '▁ì', '▁chì', 'p', 'ili', "'.", '▁', '1', '1', '8', '▁Am', 'á', "'", '▁wat', 'ye', 'j', 'be', '▁ì', '▁An', 'jela', '.', '▁Ama', "'", 'ma'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

**Meta Muse Glimmer** — 47 tokens, round-trip ✅
- ids: `[45, 3780, 19, 10525, 4593, 86, 1264, 135572, 25826, 26, 352, 3780, 17528, 77, 10525, 3780, 60482, 135572, 522, 2077, 92, 3770, 9814, 220, 13068, 3417, 463, 19, 10525, 4593, 86, 1264, 135572, 1223, 86, 3670, 26, 88222, 17528, 77] ...`
- tokens: `['A', 'ya', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ¬', 'ĠAntonio', '.', 'ĠA', 'ya', "'m", 'a', 'Ġwat', 'ya', "'u", 'ĠÃ¬', 'Ġch', 'Ã¬', 'p', 'ili', "'.", 'Ġ', '118', 'ĠAm', 'Ã¡', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ¬', 'ĠAn', 'j', 'ela', '.', 'ĠAma', "'m", 'a'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

**Mistral Large 3** — 45 tokens, round-trip ❌
- ids: `[1065, 4263, 1039, 74361, 6857, 1106, 2352, 1236, 98983, 3590, 4263, 1039, 1831, 74361, 4263, 40439, 1236, 1331, 1236, 1112, 4322, 9528, 1049, 1049, 1056, 8459, 1225, 1039, 74361, 6857, 1106, 2352, 1236, 4051, 120811, 3590, 1831, 1039, 1831, 1119] ...`
- tokens: `['A', 'ya', "'", 'wat', 'ye', 'j', 'be', 'ì', 'Antonio', '.A', 'ya', "'", 'ma', 'wat', 'ya', "'u", 'ì', 'ch', 'ì', 'p', 'ili', "'.", '1', '1', '8', 'Am', 'á', "'", 'wat', 'ye', 'j', 'be', 'ì', 'An', 'jela', '.A', 'ma', "'", 'ma', 'w'] ...`
- decoded: `Aya'watyejbeìAntonio.Aya'mawatya'uìchìpili'.118Amá'watyejbeìAnjela.Ama'mawatyauìtuix`

**Qwen3.8** — 52 tokens, round-trip ✅
- ids: `[32, 7509, 6, 28078, 8739, 73, 1323, 1624, 105, 21738, 13, 357, 7509, 2688, 64, 28078, 7509, 88445, 1624, 105, 236005, 79, 3789, 4282, 220, 16, 16, 23, 3194, 1886, 6, 28078, 8739, 73, 1323, 1624, 105, 1473, 73, 8036] ...`
- tokens: `['A', 'ya', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ', '¬', 'ĠAntonio', '.', 'ĠA', 'ya', "'m", 'a', 'Ġwat', 'ya', "'u", 'ĠÃ', '¬', 'ĠchÃ¬', 'p', 'ili', "'.", 'Ġ', '1', '1', '8', 'ĠAm', 'Ã¡', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ', '¬', 'ĠAn', 'j', 'ela'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

**DeepSeek-V4-Flash** — 53 tokens, round-trip ✅
- ids: `[35, 4789, 9, 7880, 8863, 76, 2304, 1067, 108, 27882, 16, 334, 4789, 9, 2258, 7880, 4789, 9, 87, 1067, 108, 537, 10910, 82, 3421, 11892, 223, 8610, 3167, 973, 9, 7880, 8863, 76, 2304, 1067, 108, 1417, 76, 7705] ...`
- tokens: `['A', 'ya', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ', '¬', 'ĠAntonio', '.', 'ĠA', 'ya', "'", 'ma', 'Ġwat', 'ya', "'", 'u', 'ĠÃ', '¬', 'Ġch', 'Ã¬', 'p', 'ili', "'.", 'Ġ', '118', 'ĠAm', 'Ã¡', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ', '¬', 'ĠAn', 'j', 'ela'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

**GLM-5.2** — 51 tokens, round-trip ✅
- ids: `[32, 7755, 6, 28920, 9008, 73, 1371, 1683, 105, 22378, 13, 362, 7755, 2776, 64, 28920, 7755, 90836, 1683, 105, 521, 23466, 79, 3921, 4427, 220, 112891, 3303, 1953, 6, 28920, 9008, 73, 1371, 1683, 105, 1527, 73, 8293, 13] ...`
- tokens: `['A', 'ya', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ', '¬', 'ĠAntonio', '.', 'ĠA', 'ya', "'m", 'a', 'Ġwat', 'ya', "'u", 'ĠÃ', '¬', 'Ġch', 'Ã¬', 'p', 'ili', "'.", 'Ġ', '118', 'ĠAm', 'Ã¡', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ', '¬', 'ĠAn', 'j', 'ela', '.'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

**Kimi K2.6** — 49 tokens, round-trip ✅
- ids: `[32, 8903, 6, 13527, 12927, 73, 2879, 116238, 39723, 13, 401, 8903, 14404, 64, 13527, 8903, 6, 84, 116238, 650, 25153, 79, 5585, 10636, 220, 15584, 5113, 3187, 6, 13527, 12927, 73, 2879, 116238, 2558, 73, 16147, 13, 401, 2203] ...`
- tokens: `['A', 'ya', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ¬', 'ĠAntonio', '.', 'ĠA', 'ya', "'m", 'a', 'Ġwat', 'ya', "'", 'u', 'ĠÃ¬', 'Ġch', 'Ã¬', 'p', 'ili', "'.", 'Ġ', '118', 'ĠAm', 'Ã¡', "'", 'Ġwat', 'ye', 'j', 'be', 'ĠÃ¬', 'ĠAn', 'j', 'ela', '.', 'ĠA', 'ma'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

**NLLB-200** — 42 tokens, round-trip ❌
- ids: `[35231, 248116, 1433, 187, 248086, 222, 2236, 58764, 248075, 35231, 248116, 184, 1433, 115, 248116, 248068, 2236, 10696, 27772, 7073, 79630, 1042, 248140, 248116, 1433, 187, 248086, 222, 2236, 544, 18429, 248075, 8294, 248116, 184, 1433, 115, 248068, 2236, 334] ...`
- tokens: `['▁Aya', "'", '▁wat', 'ye', 'j', 'be', '▁ì', '▁Antonio', '.', '▁Aya', "'", 'ma', '▁wat', 'ya', "'", 'u', '▁ì', '▁chì', 'pili', "'.", '▁118', '▁Am', 'á', "'", '▁wat', 'ye', 'j', 'be', '▁ì', '▁An', 'jela', '.', '▁Ama', "'", 'ma', '▁wat', 'ya', 'u', '▁ì', '▁tu'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

**ByT5 (pure byte-level)** — 109 tokens, round-trip ✅
- ids: `[68, 124, 100, 42, 35, 122, 100, 119, 124, 104, 109, 101, 104, 35, 198, 175, 35, 68, 113, 119, 114, 113, 108, 114, 49, 35, 68, 124, 100, 42, 112, 100, 35, 122, 100, 119, 124, 100, 42, 120] ...`
- tokens: `['A', 'y', 'a', "'", ' ', 'w', 'a', 't', 'y', 'e', 'j', 'b', 'e', ' ', 'Ã', '¬', ' ', 'A', 'n', 't', 'o', 'n', 'i', 'o', '.', ' ', 'A', 'y', 'a', "'", 'm', 'a', ' ', 'w', 'a', 't', 'y', 'a', "'", 'u'] ...`
- decoded: `Aya' watyejbe ì Antonio. Aya'ma watya'u ì chìpili'. 118 Amá' watyejbe ì Anjela. Ama'ma watyau ì tuix…`

---
### cok — Cuéimarusaꞌna

**Source text (first 100 chars):**
> JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…

**Tachiwin (ours)** — 52 tokens, round-trip ✅
- ids: `[35593, 338, 318, 915, 318, 1504, 502, 4016, 334, 9698, 1577, 1725, 28289, 1062, 2903, 1018, 9687, 1669, 322, 1162, 318, 2680, 334, 30658, 1577, 6762, 318, 1062, 2903, 1062, 319, 13500, 63728, 2186, 1062, 1517, 20727, 334, 2680, 334] ...`
- tokens: `['JU', 'Y', 'E', 'ĠC', 'E', 'RE', 'Ġ', 'UT', 'U', 'ĠCH', 'AT', 'AN', 'AME', 'ĠA', 'TA', 'ĠN', 'AY', 'ER', 'I', 'ĠM', 'E', 'ĠG', 'U', 'ACH', 'AT', 'UM', 'E', 'ĠA', 'TA', 'ĠA', 'F', 'ROM', 'EXICAN', 'AS', 'ĠA', 'IN', 'AĠT', 'U', 'ĠG', 'U'] ...`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

**GPT-2** — 47 tokens, round-trip ✅
- ids: `[41, 52, 48743, 327, 9338, 19255, 52, 5870, 1404, 1565, 10067, 5161, 32, 399, 4792, 1137, 40, 11948, 19348, 16219, 1404, 38340, 5161, 32, 317, 10913, 2662, 6369, 42710, 1921, 317, 28893, 309, 52, 19348, 25922, 9338, 29369, 1268, 40] ...`
- tokens: `['J', 'U', 'YE', 'ĠC', 'ERE', 'ĠUT', 'U', 'ĠCH', 'AT', 'AN', 'AME', 'ĠAT', 'A', 'ĠN', 'AY', 'ER', 'I', 'ĠME', 'ĠGU', 'ACH', 'AT', 'UME', 'ĠAT', 'A', 'ĠA', 'FR', 'OM', 'EX', 'ICAN', 'AS', 'ĠA', 'INA', 'ĠT', 'U', 'ĠGU', 'AX', 'ERE', 'ĠCU', 'IN', 'I'] ...`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 42 tokens, round-trip ✅
- ids: `[41, 32401, 36, 356, 43272, 26639, 52, 6969, 835, 1111, 2797, 92722, 452, 15108, 40, 16691, 46372, 12137, 835, 34993, 92722, 20479, 3442, 3337, 1341, 1111, 1950, 362, 33004, 70514, 46372, 3027, 43272, 41843, 691, 61656, 480, 18258, 3848, 40] ...`
- tokens: `['J', 'UY', 'E', ' C', 'ERE', ' UT', 'U', ' CH', 'AT', 'AN', 'AME', ' ATA', ' N', 'AYER', 'I', ' ME', ' GU', 'ACH', 'AT', 'UME', ' ATA', ' AF', 'ROM', 'EX', 'IC', 'AN', 'AS', ' A', 'INA', ' TU', ' GU', 'AX', 'ERE', ' CU', 'IN', 'IRA', ' G', 'UA', 'VER', 'I'] ...`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

**GPT-4o / GPT-5.x (o200k_base)** — 39 tokens, round-trip ✅
- ids: `[108388, 59125, 363, 6878, 38466, 52, 179397, 1499, 5105, 159485, 478, 29996, 40, 19811, 48526, 19102, 1228, 77230, 159485, 29250, 6443, 3922, 2022, 1499, 2158, 355, 35876, 71310, 48526, 5202, 6878, 47621, 965, 62521, 48526, 5345, 93174, 631, 1131]`
- tokens: `['JU', 'YE', ' C', 'ERE', ' UT', 'U', ' CHAT', 'AN', 'AME', ' ATA', ' N', 'AYER', 'I', ' ME', ' GU', 'ACH', 'AT', 'UME', ' ATA', ' AF', 'ROM', 'EX', 'IC', 'AN', 'AS', ' A', 'INA', ' TU', ' GU', 'AX', 'ERE', ' CU', 'IN', 'IRA', ' GU', 'AV', 'ERI', ' V', '…']`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[74158, 66943, 565, 17756, 29297, 236836, 5831, 1375, 1536, 8139, 141204, 646, 5790, 147939, 15932, 37518, 23167, 1375, 61508, 141204, 18026, 8177, 2201, 219396, 2371, 562, 28696, 52263, 667, 23908, 236917, 17756, 52957, 1204, 61106, 37518, 7008, 147939, 782, 237064]`
- tokens: `['JU', 'YE', '▁C', 'ERE', '▁UT', 'U', '▁CH', 'AT', 'AN', 'AME', '▁ATA', '▁N', 'AY', 'ERI', '▁ME', '▁GU', 'ACH', 'AT', 'UME', '▁ATA', '▁AF', 'ROM', 'EX', 'ICAN', 'AS', '▁A', 'INA', '▁TU', '▁G', 'UA', 'X', 'ERE', '▁CU', 'IN', 'IRA', '▁GU', 'AV', 'ERI', '▁V', '…']`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

**Meta Muse Glimmer** — 39 tokens, round-trip ✅
- ids: `[89685, 54458, 354, 7788, 45313, 65, 6237, 118200, 5155, 155263, 448, 48574, 53, 21906, 48337, 18840, 1068, 55147, 155263, 24477, 6681, 3995, 1899, 1442, 2082, 352, 37030, 69559, 48337, 6512, 7788, 41456, 952, 49532, 48337, 7506, 100994, 577, 1456]`
- tokens: `['JU', 'YE', 'ĠC', 'ERE', 'ĠUT', 'U', 'ĠCH', 'ATAN', 'AME', 'ĠATA', 'ĠN', 'AYER', 'I', 'ĠME', 'ĠGU', 'ACH', 'AT', 'UME', 'ĠATA', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠA', 'INA', 'ĠTU', 'ĠGU', 'AX', 'ERE', 'ĠCU', 'IN', 'IRA', 'ĠGU', 'AV', 'ERI', 'ĠV', 'âĢ¦']`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

**Mistral Large 3** — 42 tokens, round-trip ❌
- ids: `[1074, 1085, 1089, 13275, 12457, 5489, 1085, 7247, 16420, 11631, 16420, 3251, 1089, 2794, 19207, 1071, 1085, 66823, 3313, 128309, 16420, 12763, 4755, 5180, 1088, 6048, 1065, 3251, 11941, 3174, 3313, 17869, 1085, 13339, 12457, 97829, 3174, 9474, 6970, 69940] ...`
- tokens: `['J', 'U', 'Y', 'EC', 'ERE', 'UT', 'U', 'CH', 'ATA', 'NAME', 'ATA', 'NA', 'Y', 'ER', 'IME', 'G', 'U', 'ACH', 'AT', 'UME', 'ATA', 'AF', 'RO', 'ME', 'X', 'IC', 'A', 'NA', 'SA', 'IN', 'AT', 'UG', 'U', 'AX', 'ERE', 'CU', 'IN', 'IR', 'AG', 'UA'] ...`
- decoded: `JUYECEREUTUCHATANAMEATANAYERIMEGUACHATUMEATAAFROMEXICANASAINATUGUAXERECUINIRAGUAVERIV`

**Qwen3.8** — 41 tokens, round-trip ✅
- ids: `[41, 30271, 36, 351, 40775, 24744, 52, 6612, 185671, 2642, 88462, 443, 14337, 40, 15813, 43763, 11534, 802, 32772, 88462, 19280, 3252, 3152, 1271, 1058, 1846, 357, 30857, 67064, 43763, 2860, 40775, 39397, 669, 58515, 469, 17252, 3635, 40, 629] ...`
- tokens: `['J', 'UY', 'E', 'ĠC', 'ERE', 'ĠUT', 'U', 'ĠCH', 'ATAN', 'AME', 'ĠATA', 'ĠN', 'AYER', 'I', 'ĠME', 'ĠGU', 'ACH', 'AT', 'UME', 'ĠATA', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠA', 'INA', 'ĠTU', 'ĠGU', 'AX', 'ERE', 'ĠCU', 'IN', 'IRA', 'ĠG', 'UA', 'VER', 'I', 'ĠV'] ...`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[69380, 85021, 345, 14641, 49618, 55, 8387, 2063, 2551, 28259, 334, 12061, 471, 13836, 1647, 43, 23602, 63182, 26601, 2063, 88717, 334, 12061, 26174, 12080, 9022, 2848, 2551, 2726, 334, 47884, 78374, 63182, 28984, 14641, 59275, 1922, 78564, 63182, 12875] ...`
- tokens: `['JU', 'YE', 'ĠC', 'ERE', 'ĠUT', 'U', 'ĠCH', 'AT', 'AN', 'AME', 'ĠA', 'TA', 'ĠN', 'AY', 'ER', 'I', 'ĠME', 'ĠGU', 'ACH', 'AT', 'UME', 'ĠA', 'TA', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠA', 'INA', 'ĠTU', 'ĠGU', 'AX', 'ERE', 'ĠCU', 'IN', 'IRA', 'ĠGU', 'AV'] ...`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

**GLM-5.2** — 42 tokens, round-trip ✅
- ids: `[41, 31170, 36, 356, 41933, 25479, 52, 6826, 828, 1093, 2729, 90854, 451, 14755, 40, 16278, 45004, 11867, 828, 33730, 90854, 19847, 3361, 3257, 1317, 1093, 1911, 362, 31769, 68901, 45004, 2954, 41933, 40518, 687, 60133, 479, 17756, 3763, 40] ...`
- tokens: `['J', 'UY', 'E', 'ĠC', 'ERE', 'ĠUT', 'U', 'ĠCH', 'AT', 'AN', 'AME', 'ĠATA', 'ĠN', 'AYER', 'I', 'ĠME', 'ĠGU', 'ACH', 'AT', 'UME', 'ĠATA', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠA', 'INA', 'ĠTU', 'ĠGU', 'AX', 'ERE', 'ĠCU', 'IN', 'IRA', 'ĠG', 'UA', 'VER', 'I'] ...`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

**Kimi K2.6** — 42 tokens, round-trip ✅
- ids: `[41, 49040, 36, 396, 23538, 46251, 52, 11114, 1192, 1584, 4514, 127757, 575, 20025, 40, 31181, 67217, 14584, 1192, 71069, 127757, 28419, 6572, 3891, 1883, 1584, 2563, 401, 61629, 104202, 67217, 5526, 23538, 78264, 890, 95243, 603, 25633, 7579, 40] ...`
- tokens: `['J', 'UY', 'E', 'ĠC', 'ERE', 'ĠUT', 'U', 'ĠCH', 'AT', 'AN', 'AME', 'ĠATA', 'ĠN', 'AYER', 'I', 'ĠME', 'ĠGU', 'ACH', 'AT', 'UME', 'ĠATA', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠA', 'INA', 'ĠTU', 'ĠGU', 'AX', 'ERE', 'ĠCU', 'IN', 'IRA', 'ĠG', 'UA', 'VER', 'I'] ...`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

**NLLB-200** — 45 tokens, round-trip ❌
- ids: `[173772, 98291, 152, 122100, 261, 49245, 41984, 47, 248098, 145280, 248059, 47, 21190, 248219, 235800, 61379, 155675, 139714, 43, 26231, 248100, 248059, 47, 70, 51223, 13646, 79715, 12612, 3464, 7846, 70, 78458, 12890, 212, 68515, 248747, 122100, 125584, 133729, 16792] ...`
- tokens: `['▁JU', 'YE', '▁C', 'ERE', '▁U', 'TU', '▁CH', 'ATA', 'N', 'AME', '▁', 'ATA', '▁NA', 'Y', 'ERI', '▁ME', '▁GU', 'ACH', 'AT', 'UM', 'E', '▁', 'ATA', '▁A', 'FR', 'OM', 'EX', 'IC', 'AN', 'AS', '▁A', 'INA', '▁TU', '▁G', 'UA', 'X', 'ERE', '▁CU', 'INI', 'RA'] ...`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[77, 88, 92, 72, 35, 70, 72, 85, 72, 35, 88, 87, 88, 35, 70, 75, 68, 87, 68, 81, 68, 80, 72, 35, 68, 87, 68, 35, 81, 68, 92, 72, 85, 76, 35, 80, 72, 35, 74, 88] ...`
- tokens: `['J', 'U', 'Y', 'E', ' ', 'C', 'E', 'R', 'E', ' ', 'U', 'T', 'U', ' ', 'C', 'H', 'A', 'T', 'A', 'N', 'A', 'M', 'E', ' ', 'A', 'T', 'A', ' ', 'N', 'A', 'Y', 'E', 'R', 'I', ' ', 'M', 'E', ' ', 'G', 'U'] ...`
- decoded: `JUYE CERE UTU CHATANAME ATA NAYERI ME GUACHATUME ATA AFROMEXICANAS AINA TU GUAXERE CUINIRA GUAVERI V…`

---
### cux — Cuicateco yeⁿꞌe Tepeuxila

**Source text (first 100 chars):**
> III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…

**Tachiwin (ours)** — 28 tokens, round-trip ✅
- ids: `[7044, 988, 605, 869, 35723, 25373, 14204, 1430, 48807, 34192, 9579, 6056, 25930, 834, 1017, 34837, 40167, 4487, 22805, 859, 5806, 605, 11725, 605, 869, 35723, 2495, 1506]`
- tokens: `['III', '.ĠN', 'di', 'chiĠ', 'yaâģ¿', 'ĠiyêŀĮaâģ¿', 'Ġchiâģ¿', 'Ġdi', 'iâģ¿Ġn', 'tiyu', 'âģ¿Ġnd', 'ucuĠ', 'iyêŀĮaâģ¿', 'Ġnd', 'iti', 'âģ¿ĠyeêŀĮeâģ¿', 'ĠyaêŀĮaâģ¿', 'ĠV', 'aquiêŀĮ', 'iy', 'aêŀĮaĠn', 'di', 'cuĠn', 'di', 'chiĠ', 'yaâģ¿', 'ĠêŀĮ', 'âĢ¦']`
- decoded: `III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…`

**GPT-2** — 85 tokens, round-trip ✅
- ids: `[10855, 13, 399, 67, 16590, 21349, 46256, 123, 1312, 88, 166, 252, 234, 64, 46256, 123, 33166, 46256, 123, 2566, 72, 46256, 123, 299, 83, 7745, 84, 46256, 123, 299, 6077, 84, 1312, 88, 166, 252, 234, 64, 46256, 123] ...`
- tokens: `['III', '.', 'ĠN', 'd', 'ichi', 'Ġya', 'âģ', '¿', 'Ġi', 'y', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġchi', 'âģ', '¿', 'Ġdi', 'i', 'âģ', '¿', 'Ġn', 't', 'iy', 'u', 'âģ', '¿', 'Ġn', 'duc', 'u', 'Ġi', 'y', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿'] ...`
- decoded: `III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 76 tokens, round-trip ✅
- ids: `[23440, 13, 88468, 41652, 13835, 53233, 123, 51514, 166, 252, 234, 64, 53233, 123, 26883, 53233, 123, 1891, 72, 53233, 123, 308, 10462, 41101, 53233, 123, 15953, 1791, 84, 51514, 166, 252, 234, 64, 53233, 123, 15953, 12583, 53233, 123] ...`
- tokens: `['III', '.', ' Nd', 'ichi', ' ya', '�', '�', ' iy', '�', '�', '�', 'a', '�', '�', ' chi', '�', '�', ' di', 'i', '�', '�', ' n', 'ti', 'yu', '�', '�', ' nd', 'uc', 'u', ' iy', '�', '�', '�', 'a', '�', '�', ' nd', 'iti', '�', '�'] ...`
- decoded: `III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…`

**GPT-4o / GPT-5.x (o200k_base)** — 74 tokens, round-trip ✅
- ids: `[23565, 13, 42648, 44252, 2289, 37127, 123, 16626, 166, 252, 234, 64, 37127, 123, 13069, 37127, 123, 1320, 72, 37127, 123, 35440, 22504, 37127, 123, 297, 7452, 84, 16626, 166, 252, 234, 64, 37127, 123, 297, 133191, 37127, 123, 9225] ...`
- tokens: `['III', '.', ' Nd', 'ichi', ' ya', '�', '�', ' iy', '�', '�', '�', 'a', '�', '�', ' chi', '�', '�', ' di', 'i', '�', '�', ' nti', 'yu', '�', '�', ' n', 'duc', 'u', ' iy', '�', '�', '�', 'a', '�', '�', ' n', 'diti', '�', '�', ' ye'] ...`
- decoded: `III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…`

**Gemma 4** — 51 tokens, round-trip ✅
- ids: `[10121, 236761, 17950, 29801, 4334, 243698, 52085, 243265, 236746, 243698, 8665, 243698, 1001, 236747, 243698, 538, 3916, 27055, 243698, 19783, 68346, 52085, 243265, 236746, 243698, 19783, 4037, 243698, 12444, 243265, 236744, 243698, 4334, 243265, 236746, 243698, 18329, 28539, 243265, 21814] ...`
- tokens: `['III', '.', '▁Nd', 'ichi', '▁ya', 'ⁿ', '▁iy', 'ꞌ', 'a', 'ⁿ', '▁chi', 'ⁿ', '▁di', 'i', 'ⁿ', '▁n', 'ti', 'yu', 'ⁿ', '▁nd', 'ucu', '▁iy', 'ꞌ', 'a', 'ⁿ', '▁nd', 'iti', 'ⁿ', '▁ye', 'ꞌ', 'e', 'ⁿ', '▁ya', 'ꞌ', 'a', 'ⁿ', '▁Va', 'qui', 'ꞌ', 'iya'] ...`
- decoded: `III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…`

**Meta Muse Glimmer** — 75 tokens, round-trip ✅
- ids: `[13187, 26, 68762, 28497, 4851, 14234, 136, 32751, 177, 252, 234, 77, 14234, 136, 9552, 14234, 136, 814, 85, 14234, 136, 307, 2033, 50396, 14234, 136, 307, 673, 5952, 32751, 177, 252, 234, 77, 14234, 136, 13357, 4674, 14234, 136] ...`
- tokens: `['III', '.', 'ĠNd', 'ichi', 'Ġya', 'âģ', '¿', 'Ġiy', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġchi', 'âģ', '¿', 'Ġdi', 'i', 'âģ', '¿', 'Ġn', 'ti', 'yu', 'âģ', '¿', 'Ġn', 'du', 'cu', 'Ġiy', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġnd', 'iti', 'âģ', '¿'] ...`
- decoded: `III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…`

**Mistral Large 3** — 29 tokens, round-trip ❌
- ids: `[7622, 8787, 1100, 1521, 5077, 2464, 1121, 1664, 12314, 1594, 5077, 2042, 2359, 2386, 1121, 1421, 1276, 41933, 3566, 17498, 1086, 42046, 4743, 4263, 1421, 1290, 2042, 1521, 21652]`
- tokens: `['III', '.N', 'd', 'ich', 'iy', 'ai', 'y', 'ach', 'idi', 'int', 'iy', 'und', 'uc', 'ui', 'y', 'and', 'it', 'iye', 'ey', 'aa', 'V', 'aqu', 'ii', 'ya', 'and', 'ic', 'und', 'ich', 'iya']`
- decoded: `III.NdichiyaiyachidiintiyunducuiyanditiyeeyaaVaquiiyaandicundichiya`

**Qwen3.8** — 74 tokens, round-trip ✅
- ids: `[21912, 13, 84353, 39213, 13135, 50382, 123, 48717, 166, 252, 234, 64, 50382, 123, 24977, 50382, 123, 1789, 72, 50382, 123, 307, 9945, 38672, 50382, 123, 15124, 164168, 48717, 166, 252, 234, 64, 50382, 123, 15124, 11950, 50382, 123, 18886] ...`
- tokens: `['III', '.', 'ĠNd', 'ichi', 'Ġya', 'âģ', '¿', 'Ġiy', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġchi', 'âģ', '¿', 'Ġdi', 'i', 'âģ', '¿', 'Ġn', 'ti', 'yu', 'âģ', '¿', 'Ġnd', 'ucu', 'Ġiy', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġnd', 'iti', 'âģ', '¿', 'Ġye'] ...`
- decoded: `III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…`

**DeepSeek-V4-Flash** — 67 tokens, round-trip ✅
- ids: `[11851, 16, 81299, 33361, 13639, 102359, 1008, 91, 169, 255, 237, 67, 102359, 23442, 102359, 1298, 75, 102359, 313, 9417, 41541, 102359, 39350, 1497, 87, 1008, 91, 169, 255, 237, 67, 102359, 39350, 11748, 102359, 13965, 169, 255, 237, 71] ...`
- tokens: `['III', '.', 'ĠNd', 'ichi', 'Ġya', 'âģ¿', 'Ġi', 'y', 'ê', 'ŀ', 'Į', 'a', 'âģ¿', 'Ġchi', 'âģ¿', 'Ġdi', 'i', 'âģ¿', 'Ġn', 'ti', 'yu', 'âģ¿', 'Ġnd', 'uc', 'u', 'Ġi', 'y', 'ê', 'ŀ', 'Į', 'a', 'âģ¿', 'Ġnd', 'iti', 'âģ¿', 'Ġye', 'ê', 'ŀ', 'Į', 'e'] ...`
- decoded: `III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…`

**GLM-5.2** — 76 tokens, round-trip ✅
- ids: `[22556, 13, 86643, 40329, 13517, 51791, 123, 50084, 166, 252, 234, 64, 51791, 123, 25718, 51791, 123, 1853, 72, 51791, 123, 308, 10246, 39782, 51791, 123, 15569, 1754, 84, 50084, 166, 252, 234, 64, 51791, 123, 15569, 12297, 51791, 123] ...`
- tokens: `['III', '.', 'ĠNd', 'ichi', 'Ġya', 'âģ', '¿', 'Ġiy', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġchi', 'âģ', '¿', 'Ġdi', 'i', 'âģ', '¿', 'Ġn', 'ti', 'yu', 'âģ', '¿', 'Ġnd', 'uc', 'u', 'Ġiy', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġnd', 'iti', 'âģ', '¿'] ...`
- decoded: `III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…`

**Kimi K2.6** — 75 tokens, round-trip ✅
- ids: `[30805, 13, 105170, 62998, 21676, 26850, 123, 95825, 166, 252, 234, 64, 26850, 123, 56071, 26850, 123, 2694, 72, 26850, 123, 47598, 5769, 84, 26850, 123, 19997, 2576, 84, 95825, 166, 252, 234, 64, 26850, 123, 19997, 23465, 26850, 123] ...`
- tokens: `['III', '.', 'ĠNd', 'ichi', 'Ġya', 'âģ', '¿', 'Ġiy', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġchi', 'âģ', '¿', 'Ġdi', 'i', 'âģ', '¿', 'Ġnt', 'iy', 'u', 'âģ', '¿', 'Ġnd', 'uc', 'u', 'Ġiy', 'ê', 'ŀ', 'Į', 'a', 'âģ', '¿', 'Ġnd', 'iti', 'âģ', '¿'] ...`
- decoded: `III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…`

**NLLB-200** — 38 tokens, round-trip ❌
- ids: `[16060, 248075, 7702, 981, 4068, 3192, 252109, 4, 12762, 44082, 2981, 43680, 29395, 1107, 3192, 252109, 4, 490, 30685, 367, 252109, 11, 160, 252109, 4, 3347, 4687, 252109, 18869, 252109, 248060, 964, 1107, 238976, 4068, 248059, 252109, 284]`
- tokens: `['▁III', '.', '▁Ndi', 'chi', '▁yan', '▁iy', 'ꞌ', 'an', '▁chin', '▁diin', '▁nti', 'yun', '▁ndu', 'cu', '▁iy', 'ꞌ', 'an', '▁nd', 'itin', '▁ye', 'ꞌ', 'en', '▁ya', 'ꞌ', 'an', '▁Va', 'qui', 'ꞌ', 'iya', 'ꞌ', 'a', '▁ndi', 'cu', '▁ndichi', '▁yan', '▁', 'ꞌ', '...']`
- decoded: `III. Ndichi yan iyꞌan chin diin ntiyun nducu iyꞌan nditin yeꞌen yaꞌan Vaquiꞌiyaꞌa ndicu ndichi yan ꞌ…`

**ByT5 (pure byte-level)** — 137 tokens, round-trip ✅
- ids: `[76, 76, 76, 49, 35, 81, 103, 108, 102, 107, 108, 35, 124, 100, 229, 132, 194, 35, 108, 124, 237, 161, 143, 100, 229, 132, 194, 35, 102, 107, 108, 229, 132, 194, 35, 103, 108, 108, 229, 132] ...`
- tokens: `['I', 'I', 'I', '.', ' ', 'N', 'd', 'i', 'c', 'h', 'i', ' ', 'y', 'a', 'â', '\x81', '¿', ' ', 'i', 'y', 'ê', '\x9e', '\x8c', 'a', 'â', '\x81', '¿', ' ', 'c', 'h', 'i', 'â', '\x81', '¿', ' ', 'd', 'i', 'i', 'â', '\x81'] ...`
- decoded: `III. Ndichi yaⁿ iyꞌaⁿ chiⁿ diiⁿ ntiyuⁿ nducu iyꞌaⁿ nditiⁿ yeꞌeⁿ yaꞌaⁿ Vaquiꞌiyaꞌa ndicu ndichi yaⁿ ꞌ…`

---
### var — Warijio

**Source text (first 100 chars):**
> IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…

**Tachiwin (ours)** — 51 tokens, round-trip ✅
- ids: `[24596, 58428, 8027, 4934, 2271, 334, 323, 8720, 1062, 323, 15063, 34428, 6033, 28289, 3895, 314, 3301, 17279, 7677, 58877, 17690, 28628, 1062, 319, 13500, 63728, 2186, 2805, 323, 11126, 320, 20447, 328, 4187, 11159, 2215, 16209, 2433, 4696, 41833] ...`
- tokens: `['IJ', 'IAĠ', 'GU', 'Ãį', 'AĠ', 'U', 'J', 'Ãļ', 'ĠA', 'J', 'AE', 'ĠKU', 'IP', 'AME', 'ĠW', 'A', 'Ãģ', 'MI', 'ĠIN', 'DÃį', 'GEN', 'AĠY', 'ĠA', 'F', 'ROM', 'EXICAN', 'AS', 'ĠO', 'J', 'EE', 'G', 'AĠM', 'O', 'CH', 'IK', 'AC', 'HI', 'AM', 'IĠ', 'UTE'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

**GPT-2** — 54 tokens, round-trip ✅
- ids: `[23852, 3539, 19348, 38638, 32, 471, 41, 127, 248, 25347, 14242, 509, 52, 4061, 10067, 16400, 127, 223, 8895, 24413, 38638, 35353, 32, 575, 317, 10913, 2662, 6369, 42710, 1921, 440, 41, 6500, 9273, 13070, 3398, 18694, 16219, 40, 43870] ...`
- tokens: `['IJ', 'IA', 'ĠGU', 'Ãį', 'A', 'ĠU', 'J', 'Ã', 'ļ', 'ĠAJ', 'AE', 'ĠK', 'U', 'IP', 'AME', 'ĠWA', 'Ã', 'ģ', 'MI', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠY', 'ĠA', 'FR', 'OM', 'EX', 'ICAN', 'AS', 'ĠO', 'J', 'EE', 'GA', 'ĠMO', 'CH', 'IK', 'ACH', 'I', 'AMI'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 48 tokens, round-trip ✅
- ids: `[77786, 5987, 46372, 53320, 32, 549, 41, 71594, 34050, 13983, 735, 2327, 47, 2797, 29666, 44801, 9972, 19877, 53320, 11332, 32, 816, 20479, 3442, 3337, 1341, 1111, 1950, 507, 41, 7244, 16519, 11672, 2198, 29661, 99668, 67668, 549, 2505, 27486] ...`
- tokens: `['IJ', 'IA', ' GU', 'Í', 'A', ' U', 'J', 'Ú', ' AJ', 'AE', ' K', 'UI', 'P', 'AME', ' WA', 'Á', 'MI', ' IND', 'Í', 'GEN', 'A', ' Y', ' AF', 'ROM', 'EX', 'IC', 'AN', 'AS', ' O', 'J', 'EE', 'GA', ' MO', 'CH', 'IK', 'ACHI', 'AMI', ' U', 'TE', 'WA'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

**GPT-4o / GPT-5.x (o200k_base)** — 46 tokens, round-trip ✅
- ids: `[86854, 7068, 48526, 86660, 601, 41, 20136, 59598, 18029, 89121, 3799, 5105, 31598, 7711, 15470, 37642, 8463, 15296, 32, 865, 29250, 6443, 3922, 2022, 1499, 2158, 532, 41, 10264, 16328, 25141, 3583, 22091, 148766, 98564, 601, 5075, 26913, 3646, 5859] ...`
- tokens: `['IJ', 'IA', ' GU', 'ÍA', ' U', 'J', 'Ú', ' AJ', 'AE', ' KU', 'IP', 'AME', ' WA', 'Á', 'MI', ' IND', 'Í', 'GEN', 'A', ' Y', ' AF', 'ROM', 'EX', 'IC', 'AN', 'AS', ' O', 'J', 'EE', 'GA', ' MO', 'CH', 'IK', 'ACHI', 'AMI', ' U', 'TE', 'WA', 'EM', 'É'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

**Gemma 4** — 45 tokens, round-trip ✅
- ids: `[107007, 5299, 37518, 89112, 749, 236863, 239403, 43155, 14196, 91408, 4012, 8139, 31582, 238291, 12154, 18524, 238999, 16667, 236776, 895, 18026, 8177, 2201, 219396, 2371, 708, 188332, 10032, 17231, 2293, 19994, 23167, 53052, 236777, 749, 5270, 14015, 3158, 237642, 72744] ...`
- tokens: `['IJ', 'IA', '▁GU', 'ÍA', '▁U', 'J', 'Ú', '▁AJ', 'AE', '▁KU', 'IP', 'AME', '▁WA', 'Á', 'MI', '▁IND', 'Í', 'GEN', 'A', '▁Y', '▁AF', 'ROM', 'EX', 'ICAN', 'AS', '▁O', 'JEE', 'GA', '▁MO', 'CH', 'IK', 'ACH', 'IAM', 'I', '▁U', 'TE', 'WA', 'EM', 'É', '▁SIN'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

**Meta Muse Glimmer** — 46 tokens, round-trip ✅
- ids: `[68380, 5864, 48337, 86007, 574, 54, 28652, 46675, 24465, 116155, 3765, 5155, 39926, 12983, 12974, 47736, 16302, 16776, 45, 939, 24477, 6681, 3995, 1899, 1442, 2082, 185547, 6407, 12909, 29814, 2995, 22551, 18840, 53, 90162, 574, 4789, 26599, 3326, 9054] ...`
- tokens: `['IJ', 'IA', 'ĠGU', 'ÃįA', 'ĠU', 'J', 'Ãļ', 'ĠAJ', 'AE', 'ĠKU', 'IP', 'AME', 'ĠWA', 'Ãģ', 'MI', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠY', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠOJ', 'EE', 'GA', 'ĠMO', 'CH', 'IK', 'ACH', 'I', 'AMI', 'ĠU', 'TE', 'WA', 'EM', 'Ãī'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

**Mistral Large 3** — 54 tokens, round-trip ❌
- ids: `[1073, 1074, 1073, 6970, 1085, 1205, 117778, 1074, 1218, 1065, 1074, 32484, 1075, 8442, 12118, 5180, 32111, 1193, 1077, 3022, 6999, 1205, 19527, 3251, 1089, 12763, 4755, 5180, 1088, 6048, 1065, 3251, 19124, 1074, 16748, 1071, 6758, 1079, 7247, 65015] ...`
- tokens: `['I', 'J', 'I', 'AG', 'U', 'Í', 'AU', 'J', 'Ú', 'A', 'J', 'AE', 'K', 'UI', 'PA', 'ME', 'WA', 'Á', 'M', 'II', 'ND', 'Í', 'GE', 'NA', 'Y', 'AF', 'RO', 'ME', 'X', 'IC', 'A', 'NA', 'SO', 'J', 'EE', 'G', 'AM', 'O', 'CH', 'IK'] ...`
- decoded: `IJIAGUÍAUJÚAJAEKUIPAMEWAÁMIINDÍGENAYAFROMEXICANASOJEEGAMOCHIKACHIAMIUTEWAEMÉSINYOIVIRUS`

**Qwen3.8** — 47 tokens, round-trip ✅
- ids: `[74063, 5681, 43763, 178308, 533, 41, 68113, 31857, 13276, 710, 2202, 47, 2642, 27634, 42254, 9481, 18733, 50467, 10762, 32, 783, 19280, 3252, 3152, 1271, 1058, 1846, 496, 41, 6878, 15653, 11090, 2080, 27629, 95163, 64318, 533, 2366, 25544, 2629] ...`
- tokens: `['IJ', 'IA', 'ĠGU', 'ÃįA', 'ĠU', 'J', 'Ãļ', 'ĠAJ', 'AE', 'ĠK', 'UI', 'P', 'AME', 'ĠWA', 'Ãģ', 'MI', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠY', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠO', 'J', 'EE', 'GA', 'ĠMO', 'CH', 'IK', 'ACHI', 'AMI', 'ĠU', 'TE', 'WA', 'EM'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

**DeepSeek-V4-Flash** — 48 tokens, round-trip ✅
- ids: `[53332, 8305, 63182, 126626, 628, 44, 61767, 40514, 21854, 117347, 4493, 28259, 38283, 28064, 16004, 38915, 34004, 77860, 35, 894, 26174, 12080, 9022, 2848, 2551, 2726, 541, 44, 6729, 14752, 15502, 5087, 27976, 26601, 43, 105321, 49618, 11991, 35, 4846] ...`
- tokens: `['IJ', 'IA', 'ĠGU', 'ÃįA', 'ĠU', 'J', 'Ãļ', 'ĠAJ', 'AE', 'ĠKU', 'IP', 'AME', 'ĠWA', 'Ãģ', 'MI', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠY', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠO', 'J', 'EE', 'GA', 'ĠMO', 'CH', 'IK', 'ACH', 'I', 'AMI', 'ĠUT', 'EW', 'A', 'EM'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

**GLM-5.2** — 47 tokens, round-trip ✅
- ids: `[76077, 5863, 45004, 147687, 547, 41, 69969, 32793, 13660, 730, 2275, 47, 2729, 28466, 43451, 9768, 19281, 51877, 11080, 32, 809, 19847, 3361, 3257, 1317, 1093, 1911, 506, 41, 7099, 16114, 11413, 2149, 28461, 97734, 66083, 547, 2446, 26303, 2716] ...`
- tokens: `['IJ', 'IA', 'ĠGU', 'ÃįA', 'ĠU', 'J', 'Ãļ', 'ĠAJ', 'AE', 'ĠK', 'UI', 'P', 'AME', 'ĠWA', 'Ãģ', 'MI', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠY', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠO', 'J', 'EE', 'GA', 'ĠMO', 'CH', 'IK', 'ACHI', 'AMI', 'ĠU', 'TE', 'WA', 'EM'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

**Kimi K2.6** — 48 tokens, round-trip ✅
- ids: `[92466, 10186, 67217, 123744, 32, 794, 41, 114739, 66780, 18972, 1040, 160262, 4514, 47881, 77199, 11255, 27775, 123744, 28545, 32, 1141, 28419, 6572, 3891, 1883, 1584, 2563, 642, 41, 10152, 13575, 17037, 3208, 39122, 14584, 94317, 40, 794, 4941, 41116] ...`
- tokens: `['IJ', 'IA', 'ĠGU', 'Ãį', 'A', 'ĠU', 'J', 'Ãļ', 'ĠAJ', 'AE', 'ĠK', 'UIP', 'AME', 'ĠWA', 'Ãģ', 'MI', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠY', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠO', 'J', 'EE', 'GA', 'ĠMO', 'CH', 'IK', 'ACH', 'IAM', 'I', 'ĠU', 'TE', 'WA'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

**NLLB-200** — 51 tokens, round-trip ❌
- ids: `[117, 248194, 11351, 155675, 233097, 205979, 250039, 165874, 50533, 74644, 17329, 145280, 78075, 249855, 37617, 19160, 248091, 249957, 248222, 124533, 198, 70, 51223, 13646, 79715, 12612, 3464, 7846, 193, 248194, 74252, 248085, 37614, 39601, 30092, 17681, 74724, 217267, 261, 24972] ...`
- tokens: `['▁I', 'J', 'IA', '▁GU', 'ÍA', '▁UJ', 'Ú', '▁AJ', 'AE', '▁KU', 'IP', 'AME', '▁WA', 'Á', 'MI', '▁IN', 'D', 'Í', 'G', 'ENA', '▁Y', '▁A', 'FR', 'OM', 'EX', 'IC', 'AN', 'AS', '▁O', 'J', 'EEG', 'A', '▁MO', 'CH', 'IK', 'AC', 'HI', 'AMI', '▁U', 'TE'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

**ByT5 (pure byte-level)** — 108 tokens, round-trip ✅
- ids: `[76, 77, 76, 68, 35, 74, 88, 198, 144, 68, 35, 88, 77, 198, 157, 35, 68, 77, 68, 72, 35, 78, 88, 76, 83, 68, 80, 72, 35, 90, 68, 198, 132, 80, 76, 35, 76, 81, 71, 198] ...`
- tokens: `['I', 'J', 'I', 'A', ' ', 'G', 'U', 'Ã', '\x8d', 'A', ' ', 'U', 'J', 'Ã', '\x9a', ' ', 'A', 'J', 'A', 'E', ' ', 'K', 'U', 'I', 'P', 'A', 'M', 'E', ' ', 'W', 'A', 'Ã', '\x81', 'M', 'I', ' ', 'I', 'N', 'D', 'Ã'] ...`
- decoded: `IJIA GUÍA UJÚ AJAE KUIPAME WAÁMI INDÍGENA Y AFROMEXICANAS OJEEGA MOCHIKACHIAMI UTEWAEMÉ SINYOI VIRUS…`

---
### hus — Teenek

**Source text (first 100 chars):**
> Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…

**Tachiwin (ours)** — 34 tokens, round-trip ✅
- ids: `[2470, 621, 3245, 639, 10497, 21789, 17662, 553, 6265, 873, 31673, 9189, 818, 1612, 2638, 5351, 49504, 12389, 3981, 776, 621, 1186, 6166, 648, 596, 665, 6879, 2942, 674, 910, 8259, 1104, 347, 1506]`
- tokens: `['Ts', 'ab', 'chil', 'Ġk', 'Ã¡w', '.ĠAnĠ', 'kwent', 'al', 'omĠ', 'ey', 'alĠkâĢĻ', 'alĠanĠ', 'pu', 'lik', 'Ġkw', 'ench', 'alÃ¡bĠ', 'Lab', 'tom', ',Ġt', 'ab', 'elĠt', 'amĠt', 'ej', 'am', 'ed', 'ham', 'ejĠ', 'ax', 'eâĢĻ', 'ĠxiĠ', 'uch', 'b', 'âĢ¦']`
- decoded: `Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…`

**GPT-2** — 48 tokens, round-trip ✅
- ids: `[33758, 397, 354, 346, 479, 6557, 86, 13, 1052, 479, 86, 2470, 296, 1926, 282, 479, 447, 247, 282, 281, 17472, 1134, 479, 21006, 38009, 6557, 65, 3498, 39532, 11, 7400, 417, 21885, 573, 73, 2434, 71, 480, 73, 23272] ...`
- tokens: `['Ts', 'ab', 'ch', 'il', 'Ġk', 'Ã¡', 'w', '.', 'ĠAn', 'Ġk', 'w', 'ental', 'om', 'Ġey', 'al', 'Ġk', 'âĢ', 'Ļ', 'al', 'Ġan', 'Ġpul', 'ik', 'Ġk', 'wen', 'chal', 'Ã¡', 'b', 'ĠLab', 'tom', ',', 'Ġtab', 'el', 'Ġtam', 'Ġte', 'j', 'amed', 'h', 'ame', 'j', 'Ġaxe'] ...`
- decoded: `Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 41 tokens, round-trip ✅
- ids: `[53893, 370, 331, 321, 597, 1995, 86, 13, 1556, 30625, 6430, 316, 3999, 278, 597, 529, 278, 459, 7893, 1609, 597, 17378, 86667, 59660, 11868, 38501, 11, 90882, 26555, 63080, 3690, 71, 373, 73, 51564, 529, 38690, 577, 331, 65] ...`
- tokens: `['Ts', 'ab', 'ch', 'il', ' k', 'á', 'w', '.', ' An', ' kw', 'ental', 'om', ' ey', 'al', ' k', '’', 'al', ' an', ' pul', 'ik', ' k', 'wen', 'chal', 'áb', ' Lab', 'tom', ',', ' tabel', ' tam', ' tej', 'amed', 'h', 'ame', 'j', ' axe', '’', ' xi', ' u', 'ch', 'b'] ...`
- decoded: `Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…`

**GPT-4o / GPT-5.x (o200k_base)** — 37 tokens, round-trip ✅
- ids: `[43308, 378, 163601, 131417, 86, 13, 1689, 4364, 5095, 310, 17600, 280, 372, 45224, 448, 8778, 507, 4364, 25107, 280, 16886, 19557, 37521, 11, 85424, 10663, 32529, 8386, 71, 444, 73, 105247, 438, 26869, 23879, 65, 1131]`
- tokens: `['Ts', 'ab', 'chil', ' ká', 'w', '.', ' An', ' kw', 'ental', 'om', ' ey', 'al', ' k', '’al', ' an', ' pul', 'ik', ' kw', 'ench', 'al', 'áb', ' Lab', 'tom', ',', ' tabel', ' tam', ' tej', 'amed', 'h', 'ame', 'j', ' axe', '’', ' xi', ' uch', 'b', '…']`
- decoded: `Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…`

**Gemma 4** — 37 tokens, round-trip ✅
- ids: `[45209, 596, 182786, 150050, 236765, 236761, 1455, 13576, 5033, 542, 16724, 514, 620, 236858, 514, 614, 5372, 727, 13576, 39988, 514, 19947, 10201, 29828, 236764, 50925, 11583, 34497, 15608, 235829, 236804, 61255, 236858, 40702, 41091, 236763, 237064]`
- tokens: `['Ts', 'ab', 'chil', '▁ká', 'w', '.', '▁An', '▁kw', 'ental', 'om', '▁ey', 'al', '▁k', '’', 'al', '▁an', '▁pul', 'ik', '▁kw', 'ench', 'al', 'áb', '▁Lab', 'tom', ',', '▁tabel', '▁tam', '▁tej', 'amed', 'hame', 'j', '▁axe', '’', '▁xi', '▁uch', 'b', '…']`
- decoded: `Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…`

**Meta Muse Glimmer** — 37 tokens, round-trip ✅
- ids: `[50171, 378, 149084, 96125, 99, 26, 1223, 9852, 7044, 317, 325, 15673, 383, 39523, 315, 7562, 558, 9852, 38559, 278, 16063, 17320, 39528, 24, 49768, 13912, 23254, 11308, 84, 456, 86, 118922, 524, 39010, 21333, 78, 1456]`
- tokens: `['Ts', 'ab', 'chil', 'ĠkÃ¡', 'w', '.', 'ĠAn', 'Ġkw', 'ental', 'om', 'Ġe', 'yal', 'Ġk', 'âĢĻal', 'Ġan', 'Ġpul', 'ik', 'Ġkw', 'ench', 'al', 'Ã¡b', 'ĠLab', 'tom', ',', 'Ġtabel', 'Ġtam', 'Ġtej', 'amed', 'h', 'ame', 'j', 'Ġaxe', 'âĢĻ', 'Ġxi', 'Ġuch', 'b', 'âĢ¦']`
- decoded: `Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…`

**Mistral Large 3** — 35 tokens, round-trip ❌
- ids: `[64680, 1401, 1331, 96839, 1225, 1119, 62317, 24928, 10025, 1798, 1121, 3396, 16013, 119909, 11887, 15303, 86343, 1225, 1098, 46930, 58862, 26201, 2865, 1116, 1325, 94251, 5555, 1104, 1509, 1106, 2753, 1948, 1105, 2399, 1098]`
- tokens: `['Ts', 'ab', 'ch', 'ilk', 'á', 'w', '.An', 'kw', 'ental', 'ome', 'y', 'alk', 'alan', 'pul', 'ikk', 'wen', 'chal', 'á', 'b', 'Lab', 'tom', ',t', 'abel', 't', 'am', 'tej', 'amed', 'h', 'ame', 'j', 'ax', 'ex', 'i', 'uch', 'b']`
- decoded: `Tsabchilkáw.AnkwentalomeyalkalanpulikkwenchalábLabtom,tabeltamtejamedhamejaxexiuchb`

**Qwen3.8** — 40 tokens, round-trip ✅
- ids: `[51018, 365, 329, 319, 580, 1886, 86, 13, 1473, 28562, 6098, 315, 3781, 278, 580, 515, 278, 449, 7491, 1524, 580, 16451, 82612, 56581, 11274, 36164, 11, 86691, 24666, 59893, 3486, 71, 368, 73, 48765, 515, 36346, 185169, 65, 1873]`
- tokens: `['Ts', 'ab', 'ch', 'il', 'Ġk', 'Ã¡', 'w', '.', 'ĠAn', 'Ġkw', 'ental', 'om', 'Ġey', 'al', 'Ġk', 'âĢĻ', 'al', 'Ġan', 'Ġpul', 'ik', 'Ġk', 'wen', 'chal', 'Ã¡b', 'ĠLab', 'tom', ',', 'Ġtabel', 'Ġtam', 'Ġtej', 'amed', 'h', 'ame', 'j', 'Ġaxe', 'âĢĻ', 'Ġxi', 'Ġuch', 'b', 'âĢ¦']`
- decoded: `Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…`

**DeepSeek-V4-Flash** — 40 tokens, round-trip ✅
- ids: `[36660, 425, 348, 321, 473, 973, 89, 16, 1417, 25101, 4717, 316, 3501, 282, 473, 442, 282, 411, 8430, 635, 473, 19566, 61405, 43592, 13005, 69094, 14, 83076, 27902, 47366, 6123, 74, 691, 76, 81489, 442, 44357, 114535, 68, 1248]`
- tokens: `['Ts', 'ab', 'ch', 'il', 'Ġk', 'Ã¡', 'w', '.', 'ĠAn', 'Ġkw', 'ental', 'om', 'Ġey', 'al', 'Ġk', 'âĢĻ', 'al', 'Ġan', 'Ġpul', 'ik', 'Ġk', 'wen', 'chal', 'Ã¡b', 'ĠLab', 'tom', ',', 'Ġtabel', 'Ġtam', 'Ġtej', 'amed', 'h', 'ame', 'j', 'Ġaxe', 'âĢĻ', 'Ġxi', 'Ġuch', 'b', 'âĢ¦']`
- decoded: `Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…`

**GLM-5.2** — 41 tokens, round-trip ✅
- ids: `[52445, 370, 331, 321, 595, 1953, 86, 13, 1527, 29413, 6296, 316, 3912, 278, 595, 527, 278, 458, 7737, 1579, 595, 16929, 84862, 58157, 11602, 37207, 11, 89040, 25398, 61546, 3606, 71, 373, 73, 50134, 527, 37395, 575, 331, 65] ...`
- tokens: `['Ts', 'ab', 'ch', 'il', 'Ġk', 'Ã¡', 'w', '.', 'ĠAn', 'Ġkw', 'ental', 'om', 'Ġey', 'al', 'Ġk', 'âĢĻ', 'al', 'Ġan', 'Ġpul', 'ik', 'Ġk', 'wen', 'chal', 'Ã¡b', 'ĠLab', 'tom', ',', 'Ġtabel', 'Ġtam', 'Ġtej', 'amed', 'h', 'ame', 'j', 'Ġaxe', 'âĢĻ', 'Ġxi', 'Ġu', 'ch', 'b'] ...`
- decoded: `Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…`

**Kimi K2.6** — 42 tokens, round-trip ✅
- ids: `[45015, 424, 124508, 718, 3187, 86, 13, 2558, 26290, 5566, 329, 5915, 283, 718, 553, 283, 519, 12863, 2046, 26290, 56868, 283, 3187, 65, 21279, 42972, 11, 258, 2016, 39740, 1294, 73, 5796, 71, 498, 73, 117185, 553, 51021, 105260] ...`
- tokens: `['Ts', 'ab', 'chil', 'Ġk', 'Ã¡', 'w', '.', 'ĠAn', 'Ġkw', 'ental', 'om', 'Ġey', 'al', 'Ġk', 'âĢĻ', 'al', 'Ġan', 'Ġpul', 'ik', 'Ġkw', 'ench', 'al', 'Ã¡', 'b', 'ĠLab', 'tom', ',', 'Ġt', 'abel', 'Ġtam', 'Ġte', 'j', 'amed', 'h', 'ame', 'j', 'Ġaxe', 'âĢĻ', 'Ġxi', 'Ġuch'] ...`
- decoded: `Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…`

**NLLB-200** — 37 tokens, round-trip ❌
- ids: `[109, 27722, 163637, 9619, 248083, 248075, 544, 559, 24832, 58, 6443, 41, 8, 3, 41, 111, 1350, 595, 33773, 119476, 15377, 12952, 26921, 248079, 112486, 1622, 172, 3521, 76, 243710, 248086, 178277, 3, 3512, 4642, 248076, 284]`
- tokens: `['▁T', 'sab', 'chil', '▁ká', 'w', '.', '▁An', '▁kw', 'ental', 'om', '▁ey', 'al', '▁k', '<unk>', 'al', '▁an', '▁pu', 'lik', '▁kwen', 'chal', 'áb', '▁Lab', 'tom', ',', '▁tabel', '▁tam', '▁te', 'jam', 'ed', 'hame', 'j', '▁axe', '<unk>', '▁xi', '▁uch', 'b', '...']`
- decoded: `Tsabchil káw. An kwentalom eyal k<unk>al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe<unk>…`

**ByT5 (pure byte-level)** — 109 tokens, round-trip ✅
- ids: `[87, 118, 100, 101, 102, 107, 108, 111, 35, 110, 198, 164, 122, 49, 35, 68, 113, 35, 110, 122, 104, 113, 119, 100, 111, 114, 112, 35, 104, 124, 100, 111, 35, 110, 229, 131, 156, 100, 111, 35] ...`
- tokens: `['T', 's', 'a', 'b', 'c', 'h', 'i', 'l', ' ', 'k', 'Ã', '¡', 'w', '.', ' ', 'A', 'n', ' ', 'k', 'w', 'e', 'n', 't', 'a', 'l', 'o', 'm', ' ', 'e', 'y', 'a', 'l', ' ', 'k', 'â', '\x80', '\x99', 'a', 'l', ' '] ...`
- decoded: `Tsabchil káw. An kwentalom eyal k’al an pulik kwenchaláb Labtom, tabel tam tejamedhamej axe’ xi uchb…`

---
### huv — Ombeayiüts

**Source text (first 100 chars):**
> Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…

**Tachiwin (ours)** — 28 tokens, round-trip ✅
- ids: `[314, 9029, 10153, 33577, 11580, 10905, 5499, 852, 2442, 19498, 33804, 2613, 639, 30491, 35821, 8086, 9448, 6049, 2345, 9460, 20779, 2152, 35821, 8086, 9448, 6049, 739, 1506]`
- tokens: `['A', 'agaĠ', 'EstadoĠ', 'atanĠ', 'apiÃ¼ng', 'Ġap', 'mam', 'be', 'olĠ', 'ajkÃ¼w', 'Ġmik', 'wal', 'Ġk', 'ambajĠ', 'aliw', 'ĠtiÃ¼l', 'Ġmii', 'Ã¼t', 'Ã¼w', ',Ġat', 'anĠng', 'omeĠ', 'aliw', 'ĠtiÃ¼l', 'Ġmii', 'Ã¼t', 'Ã¼', 'âĢ¦']`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

**GPT-2** — 52 tokens, round-trip ✅
- ids: `[32, 8126, 10062, 4533, 379, 272, 40391, 9116, 782, 2471, 76, 321, 1350, 349, 257, 73, 74, 9116, 86, 285, 1134, 16783, 479, 4131, 1228, 435, 14246, 46668, 9116, 75, 285, 4178, 9116, 83, 9116, 86, 11, 379, 272, 23370] ...`
- tokens: `['A', 'aga', 'ĠEst', 'ado', 'Ġat', 'an', 'Ġapi', 'Ã¼', 'ng', 'Ġap', 'm', 'am', 'be', 'ol', 'Ġa', 'j', 'k', 'Ã¼', 'w', 'Ġm', 'ik', 'wal', 'Ġk', 'amb', 'aj', 'Ġal', 'iw', 'Ġti', 'Ã¼', 'l', 'Ġm', 'ii', 'Ã¼', 't', 'Ã¼', 'w', ',', 'Ġat', 'an', 'Ġng'] ...`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 43 tokens, round-trip ✅
- ids: `[32, 12748, 41274, 58946, 6464, 2448, 983, 1469, 76, 309, 1395, 337, 26514, 74, 2448, 86, 79905, 27495, 597, 3042, 1662, 19528, 86, 9165, 36624, 296, 3893, 29758, 2448, 86, 11, 58946, 7933, 638, 19528, 86, 9165, 36624, 296, 3893] ...`
- tokens: `['A', 'aga', ' Estado', ' atan', ' api', 'ü', 'ng', ' ap', 'm', 'am', 'be', 'ol', ' aj', 'k', 'ü', 'w', ' mik', 'wal', ' k', 'amb', 'aj', ' ali', 'w', ' ti', 'ül', ' m', 'ii', 'üt', 'ü', 'w', ',', ' atan', ' ng', 'ome', ' ali', 'w', ' ti', 'ül', ' m', 'ii'] ...`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

**GPT-4o / GPT-5.x (o200k_base)** — 39 tokens, round-trip ✅
- ids: `[32, 4611, 18936, 70327, 11379, 81793, 1419, 76, 67091, 340, 7261, 84194, 86, 19752, 22314, 114801, 1255, 12719, 86, 2919, 13595, 284, 3573, 10762, 572, 86, 11, 70327, 1657, 747, 12719, 86, 2919, 13595, 284, 3573, 10762, 572, 1131]`
- tokens: `['A', 'aga', ' Estado', ' atan', ' api', 'üng', ' ap', 'm', 'ambe', 'ol', ' aj', 'kü', 'w', ' mik', 'wal', ' kamb', 'aj', ' ali', 'w', ' ti', 'ül', ' m', 'ii', 'üt', 'ü', 'w', ',', ' atan', ' ng', 'ome', ' ali', 'w', ' ti', 'ül', ' m', 'ii', 'üt', 'ü', '…']`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

**Gemma 4** — 37 tokens, round-trip ✅
- ids: `[236776, 7409, 31250, 124352, 14017, 93239, 3702, 236757, 144495, 551, 10377, 34400, 236765, 31166, 16396, 199485, 1196, 16127, 236765, 3163, 11715, 520, 3436, 165760, 236765, 236764, 124352, 3375, 761, 16127, 236765, 3163, 11715, 520, 3436, 165760, 237064]`
- tokens: `['A', 'aga', '▁Estado', '▁atan', '▁api', 'üng', '▁ap', 'm', 'ambe', 'ol', '▁aj', 'kü', 'w', '▁mik', 'wal', '▁kamb', 'aj', '▁ali', 'w', '▁ti', 'ül', '▁m', 'ii', 'ütü', 'w', ',', '▁atan', '▁ng', 'ome', '▁ali', 'w', '▁ti', 'ül', '▁m', 'ii', 'ütü', '…']`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

**Meta Muse Glimmer** — 35 tokens, round-trip ✅
- ids: `[45, 7425, 15222, 106685, 12099, 64321, 765, 39236, 1264, 337, 8396, 90291, 99, 24562, 18404, 179502, 993, 450, 13861, 8209, 7456, 138639, 102931, 99, 24, 106685, 1306, 912, 450, 13861, 8209, 7456, 138639, 102931, 1456]`
- tokens: `['A', 'aga', 'ĠEstado', 'Ġatan', 'Ġapi', 'Ã¼ng', 'Ġap', 'mam', 'be', 'ol', 'Ġaj', 'kÃ¼', 'w', 'Ġmik', 'wal', 'Ġkamb', 'aj', 'Ġal', 'iw', 'Ġti', 'Ã¼l', 'Ġmii', 'Ã¼tÃ¼', 'w', ',', 'Ġatan', 'Ġng', 'ome', 'Ġal', 'iw', 'Ġti', 'Ã¼l', 'Ġmii', 'Ã¼tÃ¼', 'âĢ¦']`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

**Mistral Large 3** — 42 tokens, round-trip ❌
- ids: `[1065, 9820, 76574, 10664, 5400, 1252, 1716, 1466, 74973, 2352, 1336, 2146, 1107, 1252, 106044, 1552, 46483, 2589, 2146, 4077, 1119, 4464, 1252, 1108, 101608, 1252, 1116, 1252, 1119, 1044, 10664, 1716, 1798, 4077, 1119, 4464, 1252, 1108, 101608, 1252] ...`
- tokens: `['A', 'aga', 'Estado', 'atan', 'api', 'ü', 'ng', 'ap', 'mam', 'be', 'ol', 'aj', 'k', 'ü', 'wm', 'ik', 'walk', 'amb', 'aj', 'ali', 'w', 'ti', 'ü', 'l', 'mii', 'ü', 't', 'ü', 'w', ',', 'atan', 'ng', 'ome', 'ali', 'w', 'ti', 'ü', 'l', 'mii', 'ü'] ...`
- decoded: `AagaEstadoatanapiüngapmambeolajküwmikwalkambajaliwtiülmiiütüw,atanngomealiwtiülmiiütü`

**Qwen3.8** — 39 tokens, round-trip ✅
- ids: `[32, 12109, 38842, 55906, 6131, 163460, 1391, 177883, 1323, 335, 24632, 193689, 86, 76112, 25553, 167929, 1573, 18418, 86, 8717, 34350, 295, 3680, 27722, 2314, 86, 11, 55906, 7531, 617, 18418, 86, 8717, 34350, 295, 3680, 27722, 2314, 1873]`
- tokens: `['A', 'aga', 'ĠEstado', 'Ġatan', 'Ġapi', 'Ã¼ng', 'Ġap', 'mam', 'be', 'ol', 'Ġaj', 'kÃ¼', 'w', 'Ġmik', 'wal', 'Ġkamb', 'aj', 'Ġali', 'w', 'Ġti', 'Ã¼l', 'Ġm', 'ii', 'Ã¼t', 'Ã¼', 'w', ',', 'Ġatan', 'Ġng', 'ome', 'Ġali', 'w', 'Ġti', 'Ã¼l', 'Ġm', 'ii', 'Ã¼t', 'Ã¼', 'âĢ¦']`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[35, 13913, 34292, 509, 276, 31494, 100958, 3799, 79, 356, 2304, 331, 35255, 77, 2134, 89, 54566, 22711, 473, 2668, 1587, 423, 23620, 20608, 24152, 292, 4268, 33828, 2134, 89, 14, 509, 276, 16819, 661, 423, 23620, 20608, 24152, 292] ...`
- tokens: `['A', 'aga', 'ĠEstado', 'Ġat', 'an', 'Ġapi', 'Ã¼ng', 'Ġap', 'm', 'am', 'be', 'ol', 'Ġaj', 'k', 'Ã¼', 'w', 'Ġmik', 'wal', 'Ġk', 'amb', 'aj', 'Ġal', 'iw', 'Ġti', 'Ã¼l', 'Ġm', 'ii', 'Ã¼t', 'Ã¼', 'w', ',', 'Ġat', 'an', 'Ġng', 'ome', 'Ġal', 'iw', 'Ġti', 'Ã¼l', 'Ġm'] ...`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

**GLM-5.2** — 40 tokens, round-trip ✅
- ids: `[32, 12460, 39953, 57450, 6330, 141041, 1443, 133286, 1371, 337, 25359, 143561, 86, 78175, 26312, 595, 2969, 1630, 18956, 86, 8985, 35348, 296, 3808, 28556, 2391, 86, 11, 57450, 7777, 635, 18956, 86, 8985, 35348, 296, 3808, 28556, 2391, 1940]`
- tokens: `['A', 'aga', 'ĠEstado', 'Ġatan', 'Ġapi', 'Ã¼ng', 'Ġap', 'mam', 'be', 'ol', 'Ġaj', 'kÃ¼', 'w', 'Ġmik', 'wal', 'Ġk', 'amb', 'aj', 'Ġali', 'w', 'Ġti', 'Ã¼l', 'Ġm', 'ii', 'Ã¼t', 'Ã¼', 'w', ',', 'Ġatan', 'Ġng', 'ome', 'Ġali', 'w', 'Ġti', 'Ã¼l', 'Ġm', 'ii', 'Ã¼t', 'Ã¼', 'âĢ¦']`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[32, 19793, 132794, 130229, 12799, 4543, 1487, 981, 76, 336, 2879, 360, 32475, 74, 4543, 86, 107521, 51536, 718, 5148, 2835, 499, 23814, 24468, 47173, 300, 6538, 66826, 4543, 86, 11, 130229, 14816, 873, 499, 23814, 24468, 47173, 300, 6538] ...`
- tokens: `['A', 'aga', 'ĠEstado', 'Ġatan', 'Ġapi', 'Ã¼', 'ng', 'Ġap', 'm', 'am', 'be', 'ol', 'Ġaj', 'k', 'Ã¼', 'w', 'Ġmik', 'wal', 'Ġk', 'amb', 'aj', 'Ġal', 'iw', 'Ġti', 'Ã¼l', 'Ġm', 'ii', 'Ã¼t', 'Ã¼', 'w', ',', 'Ġatan', 'Ġng', 'ome', 'Ġal', 'iw', 'Ġti', 'Ã¼l', 'Ġm', 'ii'] ...`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

**NLLB-200** — 36 tokens, round-trip ❌
- ids: `[70, 4246, 31324, 64007, 27072, 129609, 113487, 3623, 93, 2612, 76054, 248083, 3657, 5187, 47612, 248086, 1735, 248083, 206, 2836, 57383, 7293, 248240, 248083, 248079, 64007, 175, 1219, 1735, 248083, 206, 2836, 57383, 7293, 248240, 284]`
- tokens: `['▁A', 'aga', '▁Estado', '▁atan', '▁api', 'üng', '▁apm', 'ambe', 'ol', '▁aj', 'kü', 'w', '▁mik', 'wal', '▁kamba', 'j', '▁ali', 'w', '▁ti', 'ül', '▁mii', 'üt', 'ü', 'w', ',', '▁atan', '▁ng', 'ome', '▁ali', 'w', '▁ti', 'ül', '▁mii', 'üt', 'ü', '...']`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

**ByT5 (pure byte-level)** — 111 tokens, round-trip ✅
- ids: `[68, 100, 106, 100, 35, 72, 118, 119, 100, 103, 114, 35, 100, 119, 100, 113, 35, 100, 115, 108, 198, 191, 113, 106, 35, 100, 115, 112, 100, 112, 101, 104, 114, 111, 35, 100, 109, 110, 198, 191] ...`
- tokens: `['A', 'a', 'g', 'a', ' ', 'E', 's', 't', 'a', 'd', 'o', ' ', 'a', 't', 'a', 'n', ' ', 'a', 'p', 'i', 'Ã', '¼', 'n', 'g', ' ', 'a', 'p', 'm', 'a', 'm', 'b', 'e', 'o', 'l', ' ', 'a', 'j', 'k', 'Ã', '¼'] ...`
- decoded: `Aaga Estado atan apiüng apmambeol ajküw mikwal kambaj aliw tiül miiütüw, atan ngome aliw tiül miiütü…`

---
### hch — Wixárika, Wixárika Niukiyari

**Source text (first 100 chars):**
> TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…

**Tachiwin (ours)** — 43 tokens, round-trip ✅
- ids: `[333, 42510, 1517, 322, 3895, 27935, 322, 30333, 1162, 11596, 2708, 336, 20727, 350, 824, 1234, 2183, 1126, 5766, 1538, 40490, 873, 846, 824, 1802, 967, 617, 3396, 14116, 6327, 926, 12139, 577, 1457, 616, 2240, 1099, 11109, 1138, 1126] ...`
- tokens: `['T', 'ATS', 'IN', 'I', 'ĠW', 'AW', 'I', 'WE', 'ĠM', 'ÃĮ', 'TE', 'W', 'AĠT', 'e', 'Ã¬', 'ter', 'iĠw', 'ani', 'uĠyu', 'ki', 'eĠmen', 'ey', 'ek', 'Ã¬', 'neĠ', 'âĢľ', 'laĠ', 'cost', 'aâĢĿ', 'Ġmet', 'eh', 'eku', 'âĢĻ', 'iw', 'ak', 'a,Ġt', 'ats', 'iniĠt', 'aĠw', 'ani'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…`

**GPT-2** — 56 tokens, round-trip ✅
- ids: `[51, 33586, 1268, 40, 370, 12298, 40, 8845, 337, 127, 234, 51, 6217, 32, 1665, 127, 105, 353, 72, 266, 3216, 84, 331, 2724, 494, 1450, 2959, 988, 127, 105, 710, 564, 250, 5031, 1575, 64, 447, 251, 47091, 258] ...`
- tokens: `['T', 'ATS', 'IN', 'I', 'ĠW', 'AW', 'I', 'WE', 'ĠM', 'Ã', 'Į', 'T', 'EW', 'A', 'ĠTe', 'Ã', '¬', 'ter', 'i', 'Ġw', 'ani', 'u', 'Ġy', 'uk', 'ie', 'Ġmen', 'ey', 'ek', 'Ã', '¬', 'ne', 'ĠâĢ', 'ľ', 'la', 'Ġcost', 'a', 'âĢ', 'Ŀ', 'Ġmete', 'he'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 47 tokens, round-trip ✅
- ids: `[51, 50207, 88508, 468, 14757, 40, 12739, 386, 127, 234, 2505, 27486, 2722, 24439, 466, 72, 289, 73531, 379, 3178, 648, 3026, 1216, 1247, 24439, 818, 1054, 4355, 99802, 863, 2322, 68, 383, 12407, 529, 38181, 13637, 11, 259, 1900] ...`
- tokens: `['T', 'ATS', 'INI', ' W', 'AW', 'I', 'WE', ' M', '�', '�', 'TE', 'WA', ' Te', 'ì', 'ter', 'i', ' w', 'aniu', ' y', 'uk', 'ie', ' men', 'ey', 'ek', 'ì', 'ne', ' “', 'la', ' costa', '”', ' met', 'e', 'he', 'ku', '’', 'iw', 'aka', ',', ' t', 'ats'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…`

**GPT-4o / GPT-5.x (o200k_base)** — 42 tokens, round-trip ✅
- ids: `[51, 42222, 89017, 486, 24853, 40, 18092, 391, 87838, 5075, 26913, 2673, 3790, 45289, 286, 52224, 124600, 396, 1966, 806, 886, 3790, 611, 966, 1675, 68517, 693, 41479, 273, 4159, 438, 18970, 3578, 11, 56479, 2363, 2868, 286, 52224, 2565] ...`
- tokens: `['T', 'ATS', 'INI', ' W', 'AW', 'I', 'WE', ' M', 'Ì', 'TE', 'WA', ' Te', 'ì', 'teri', ' w', 'aniu', ' yuk', 'ie', ' men', 'ey', 'ek', 'ì', 'ne', ' “', 'la', ' costa', '”', ' mete', 'he', 'ku', '’', 'iw', 'aka', ',', ' tats', 'ini', ' ta', ' w', 'aniu', ' ni'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…`

**Gemma 4** — 41 tokens, round-trip ✅
- ids: `[236774, 51961, 68251, 31582, 29894, 11284, 587, 241898, 5270, 14015, 2474, 237241, 48680, 515, 39042, 97126, 703, 1758, 1072, 1129, 237241, 866, 999, 2149, 62639, 236919, 31407, 499, 4581, 236858, 26553, 6238, 236764, 78358, 2818, 5787, 515, 39042, 4962, 236765] ...`
- tokens: `['T', 'ATS', 'INI', '▁WA', 'WI', 'WE', '▁M', 'Ì', 'TE', 'WA', '▁Te', 'ì', 'teri', '▁w', 'aniu', '▁yuk', 'ie', '▁men', 'ey', 'ek', 'ì', 'ne', '▁“', 'la', '▁costa', '”', '▁mete', 'he', 'ku', '’', 'iw', 'aka', ',', '▁tats', 'ini', '▁ta', '▁w', 'aniu', '▁ni', 'w'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…`

**Meta Muse Glimmer** — 42 tokens, round-trip ✅
- ids: `[64, 46857, 73846, 484, 36637, 53, 20561, 376, 87941, 4789, 26599, 2600, 2077, 24807, 306, 19919, 104295, 389, 1814, 749, 971, 2077, 588, 1092, 1717, 63712, 838, 36156, 274, 3564, 524, 13861, 8187, 24, 55685, 2529, 4832, 306, 19919, 5737] ...`
- tokens: `['T', 'ATS', 'INI', 'ĠW', 'AW', 'I', 'WE', 'ĠM', 'ÃĮ', 'TE', 'WA', 'ĠTe', 'Ã¬', 'teri', 'Ġw', 'aniu', 'Ġyuk', 'ie', 'Ġmen', 'ey', 'ek', 'Ã¬', 'ne', 'ĠâĢľ', 'la', 'Ġcosta', 'âĢĿ', 'Ġmete', 'he', 'ku', 'âĢĻ', 'iw', 'aka', ',', 'Ġtats', 'ini', 'Ġta', 'Ġw', 'aniu', 'Ġni'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…`

**Mistral Large 3** — 40 tokens, round-trip ❌
- ids: `[1084, 3313, 1083, 3174, 1073, 32111, 107939, 1087, 15187, 1204, 9265, 1087, 3313, 1101, 1236, 92589, 12407, 5570, 1121, 2699, 5108, 107261, 2166, 1236, 10370, 1413, 1591, 1325, 4360, 48728, 2386, 1119, 10100, 26201, 2476, 4692, 3026, 6724, 8472, 1119]`
- tokens: `['T', 'AT', 'S', 'IN', 'I', 'WA', 'WI', 'W', 'EM', 'Ì', 'TE', 'W', 'AT', 'e', 'ì', 'teri', 'wan', 'iu', 'y', 'uk', 'iem', 'eney', 'ek', 'ì', 'nel', 'ac', 'ost', 'am', 'ete', 'hek', 'ui', 'w', 'aka', ',t', 'ats', 'init', 'aw', 'ani', 'uni', 'w']`
- decoded: `TATSINIWAWIWEMÌTEWATeìteriwaniuyukiemeneyekìnelacostametehekuiwaka,tatsinitawaniuniw`

**Qwen3.8** — 42 tokens, round-trip ✅
- ids: `[51, 47459, 84393, 457, 14006, 40, 12100, 380, 152116, 2366, 25544, 2568, 22796, 153182, 288, 69973, 203213, 627, 2859, 1155, 1183, 22796, 785, 1001, 4120, 95290, 828, 179810, 377, 11788, 515, 35851, 12949, 11, 157360, 6383, 9171, 288, 69973, 12421] ...`
- tokens: `['T', 'ATS', 'INI', 'ĠW', 'AW', 'I', 'WE', 'ĠM', 'ÃĮ', 'TE', 'WA', 'ĠTe', 'Ã¬', 'teri', 'Ġw', 'aniu', 'Ġyuk', 'ie', 'Ġmen', 'ey', 'ek', 'Ã¬', 'ne', 'ĠâĢľ', 'la', 'Ġcosta', 'âĢĿ', 'Ġmete', 'he', 'ku', 'âĢĻ', 'iw', 'aka', ',', 'Ġtats', 'ini', 'Ġta', 'Ġw', 'aniu', 'Ġni'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…`

**DeepSeek-V4-Flash** — 45 tokens, round-trip ✅
- ids: `[54, 70258, 104291, 38283, 49841, 24118, 373, 127850, 54, 11991, 35, 2242, 10910, 402, 75, 281, 40953, 383, 2104, 500, 2420, 1431, 1465, 10910, 803, 811, 4558, 111178, 430, 119387, 263, 6648, 442, 23620, 10118, 14, 259, 2760, 4981, 7875] ...`
- tokens: `['T', 'ATS', 'INI', 'ĠWA', 'WI', 'WE', 'ĠM', 'ÃĮ', 'T', 'EW', 'A', 'ĠTe', 'Ã¬', 'ter', 'i', 'Ġw', 'aniu', 'Ġy', 'uk', 'ie', 'Ġmen', 'ey', 'ek', 'Ã¬', 'ne', 'ĠâĢľ', 'la', 'Ġcosta', 'âĢĿ', 'Ġmete', 'he', 'ku', 'âĢĻ', 'iw', 'aka', ',', 'Ġt', 'ats', 'ini', 'Ġta'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…`

**GLM-5.2** — 45 tokens, round-trip ✅
- ids: `[51, 48794, 86683, 467, 14409, 40, 12451, 386, 127, 234, 2446, 26303, 2655, 23466, 129436, 289, 71876, 379, 3101, 645, 2953, 1195, 1225, 23466, 811, 1036, 4260, 97865, 854, 2270, 68, 383, 12127, 527, 36887, 13326, 11, 137246, 6591, 9446] ...`
- tokens: `['T', 'ATS', 'INI', 'ĠW', 'AW', 'I', 'WE', 'ĠM', 'Ã', 'Į', 'TE', 'WA', 'ĠTe', 'Ã¬', 'teri', 'Ġw', 'aniu', 'Ġy', 'uk', 'ie', 'Ġmen', 'ey', 'ek', 'Ã¬', 'ne', 'ĠâĢľ', 'la', 'Ġcosta', 'âĢĿ', 'Ġmet', 'e', 'he', 'ku', 'âĢĻ', 'iw', 'aka', ',', 'Ġtats', 'ini', 'Ġta'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…`

**Kimi K2.6** — 49 tokens, round-trip ✅
- ids: `[51, 61639, 116426, 558, 16763, 40, 24386, 456, 127, 234, 4941, 41116, 4254, 25153, 107062, 284, 12098, 84, 364, 4756, 1010, 6407, 2025, 1773, 25153, 1419, 1674, 7288, 3506, 64, 1207, 2998, 68, 265, 15759, 553, 23814, 16528, 11, 258] ...`
- tokens: `['T', 'ATS', 'INI', 'ĠW', 'AW', 'I', 'WE', 'ĠM', 'Ã', 'Į', 'TE', 'WA', 'ĠTe', 'Ã¬', 'teri', 'Ġw', 'ani', 'u', 'Ġy', 'uk', 'ie', 'Ġmen', 'ey', 'ek', 'Ã¬', 'ne', 'ĠâĢľ', 'la', 'Ġcost', 'a', 'âĢĿ', 'Ġmet', 'e', 'he', 'ku', 'âĢĻ', 'iw', 'aka', ',', 'Ġt'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…`

**NLLB-200** — 42 tokens, round-trip ❌
- ids: `[109, 43, 248137, 133729, 78075, 149754, 41334, 72, 250282, 24972, 29590, 2048, 248429, 6327, 9275, 248068, 44792, 116, 12068, 13519, 248429, 274, 248059, 3, 15, 55701, 3, 1059, 407, 3269, 3, 248062, 7188, 248079, 121265, 294, 133, 9275, 248068, 158] ...`
- tokens: `['▁T', 'AT', 'S', 'INI', '▁WA', 'WI', 'WE', '▁M', 'Ì', 'TE', 'WA', '▁Te', 'ì', 'teri', '▁wani', 'u', '▁yuk', 'ie', '▁mene', 'yek', 'ì', 'ne', '▁', '<unk>', 'la', '▁costa', '<unk>', '▁met', 'eh', 'eku', '<unk>', 'i', 'waka', ',', '▁tats', 'ini', '▁ta', '▁wani', 'u', '▁ni'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne <unk>la costa<unk> meteheku<unk>iwaka, tatsini …`

**ByT5 (pure byte-level)** — 112 tokens, round-trip ✅
- ids: `[87, 68, 87, 86, 76, 81, 76, 35, 90, 68, 90, 76, 90, 72, 35, 80, 198, 143, 87, 72, 90, 68, 35, 87, 104, 198, 175, 119, 104, 117, 108, 35, 122, 100, 113, 108, 120, 35, 124, 120] ...`
- tokens: `['T', 'A', 'T', 'S', 'I', 'N', 'I', ' ', 'W', 'A', 'W', 'I', 'W', 'E', ' ', 'M', 'Ã', '\x8c', 'T', 'E', 'W', 'A', ' ', 'T', 'e', 'Ã', '¬', 't', 'e', 'r', 'i', ' ', 'w', 'a', 'n', 'i', 'u', ' ', 'y', 'u'] ...`
- decoded: `TATSINI WAWIWE MÌTEWA Teìteri waniu yukie meneyekìne “la costa” meteheku’iwaka, tatsini ta waniu niw…`

---
### jac — Abxubal, Abꞌxubꞌal Poptiꞌ

**Source text (first 100 chars):**
> XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…

**Tachiwin (ours)** — 53 tokens, round-trip ✅
- ids: `[9490, 337, 577, 5638, 3955, 2707, 3955, 315, 577, 1725, 3955, 2544, 12388, 2598, 1376, 321, 10770, 577, 1714, 577, 41010, 2544, 12388, 3895, 9687, 1725, 315, 577, 1554, 7677, 58877, 17690, 41075, 577, 41010, 1062, 319, 13500, 63728, 2186] ...`
- tokens: `['XT', 'X', 'âĢĻ', 'OL', 'IL', 'ĠY', 'IL', 'B', 'âĢĻ', 'AN', 'IL', 'ĠH', 'EJ', 'ĠK', 'ON', 'H', 'OB', 'âĢĻ', 'ĠB', 'âĢĻ', 'OJ', 'ĠH', 'EJ', 'ĠW', 'AY', 'AN', 'B', 'âĢĻ', 'AL', 'ĠIN', 'DÃį', 'GEN', 'AĠB', 'âĢĻ', 'OJ', 'ĠA', 'F', 'ROM', 'EXICAN', 'AS'] ...`
- decoded: `XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…`

**GPT-2** — 61 tokens, round-trip ✅
- ids: `[25010, 55, 447, 247, 3535, 4146, 575, 4146, 33, 447, 247, 1565, 4146, 11179, 41, 509, 1340, 39, 9864, 447, 247, 347, 447, 247, 46, 41, 11179, 41, 34882, 1565, 33, 447, 247, 1847, 24413, 38638, 35353, 32, 347, 447] ...`
- tokens: `['XT', 'X', 'âĢ', 'Ļ', 'OL', 'IL', 'ĠY', 'IL', 'B', 'âĢ', 'Ļ', 'AN', 'IL', 'ĠHE', 'J', 'ĠK', 'ON', 'H', 'OB', 'âĢ', 'Ļ', 'ĠB', 'âĢ', 'Ļ', 'O', 'J', 'ĠHE', 'J', 'ĠWAY', 'AN', 'B', 'âĢ', 'Ļ', 'AL', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠB', 'âĢ'] ...`
- decoded: `XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 55 tokens, round-trip ✅
- ids: `[9213, 55, 529, 1971, 1750, 816, 1750, 33, 529, 1111, 1750, 11947, 41, 735, 715, 39, 21257, 529, 426, 529, 46, 41, 11947, 41, 25404, 1111, 33, 529, 984, 19877, 53320, 11332, 32, 426, 529, 46, 41, 20479, 3442, 3337] ...`
- tokens: `['XT', 'X', '’', 'OL', 'IL', ' Y', 'IL', 'B', '’', 'AN', 'IL', ' HE', 'J', ' K', 'ON', 'H', 'OB', '’', ' B', '’', 'O', 'J', ' HE', 'J', ' WAY', 'AN', 'B', '’', 'AL', ' IND', 'Í', 'GEN', 'A', ' B', '’', 'O', 'J', ' AF', 'ROM', 'EX'] ...`
- decoded: `XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…`

**GPT-4o / GPT-5.x (o200k_base)** — 51 tokens, round-trip ✅
- ids: `[55, 33879, 438, 3162, 2654, 865, 2654, 33, 438, 1499, 2654, 18638, 41, 190757, 39, 9122, 438, 418, 72583, 41, 18638, 41, 49907, 1499, 33, 438, 1483, 37642, 8463, 15296, 32, 418, 72583, 41, 29250, 6443, 3922, 2022, 1499, 2158] ...`
- tokens: `['X', 'TX', '’', 'OL', 'IL', ' Y', 'IL', 'B', '’', 'AN', 'IL', ' HE', 'J', ' KON', 'H', 'OB', '’', ' B', '’O', 'J', ' HE', 'J', ' WAY', 'AN', 'B', '’', 'AL', ' IND', 'Í', 'GEN', 'A', ' B', '’O', 'J', ' AF', 'ROM', 'EX', 'IC', 'AN', 'AS'] ...`
- decoded: `XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…`

**Gemma 4** — 47 tokens, round-trip ✅
- ids: `[43635, 236917, 236858, 3769, 3334, 895, 3334, 236799, 236858, 1536, 3334, 13962, 236863, 155323, 165758, 236858, 603, 236858, 181472, 13962, 236863, 67575, 1536, 236799, 236858, 1565, 18524, 238999, 16667, 236776, 603, 236858, 181472, 18026, 8177, 2201, 219396, 2371, 895, 4057] ...`
- tokens: `['XT', 'X', '’', 'OL', 'IL', '▁Y', 'IL', 'B', '’', 'AN', 'IL', '▁HE', 'J', '▁KON', 'HOB', '’', '▁B', '’', 'OJ', '▁HE', 'J', '▁WAY', 'AN', 'B', '’', 'AL', '▁IND', 'Í', 'GEN', 'A', '▁B', '’', 'OJ', '▁AF', 'ROM', 'EX', 'ICAN', 'AS', '▁Y', 'UL'] ...`
- decoded: `XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…`

**Meta Muse Glimmer** — 51 tokens, round-trip ✅
- ids: `[38777, 68, 524, 2744, 2912, 939, 2912, 46, 524, 1442, 2912, 21312, 54, 138176, 52, 7710, 524, 410, 68414, 54, 21312, 54, 120323, 1442, 46, 524, 1294, 47736, 16302, 16776, 45, 410, 68414, 54, 24477, 6681, 3995, 1899, 1442, 2082] ...`
- tokens: `['XT', 'X', 'âĢĻ', 'OL', 'IL', 'ĠY', 'IL', 'B', 'âĢĻ', 'AN', 'IL', 'ĠHE', 'J', 'ĠKON', 'H', 'OB', 'âĢĻ', 'ĠB', 'âĢĻO', 'J', 'ĠHE', 'J', 'ĠWAY', 'AN', 'B', 'âĢĻ', 'AL', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠB', 'âĢĻO', 'J', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS'] ...`
- decoded: `XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…`

**Mistral Large 3** — 46 tokens, round-trip ❌
- ids: `[32225, 1088, 8568, 9387, 1089, 9387, 1066, 5010, 9387, 7626, 92274, 2918, 1072, 53045, 18412, 1074, 7626, 1074, 1087, 25698, 5010, 1066, 4286, 32640, 1205, 19527, 3251, 18412, 1074, 12763, 4755, 5180, 1088, 6048, 1065, 3251, 101289, 4614, 10574, 3561] ...`
- tokens: `['XT', 'X', 'OL', 'IL', 'Y', 'IL', 'B', 'AN', 'IL', 'HE', 'JK', 'ON', 'H', 'OB', 'BO', 'J', 'HE', 'J', 'W', 'AY', 'AN', 'B', 'AL', 'IND', 'Í', 'GE', 'NA', 'BO', 'J', 'AF', 'RO', 'ME', 'X', 'IC', 'A', 'NA', 'SY', 'UL', 'BA', 'LE'] ...`
- decoded: `XTXOLILYILBANILHEJKONHOBBOJHEJWAYANBALINDÍGENABOJAFROMEXICANASYULBALEMERGENCIASAN`

**Qwen3.8** — 53 tokens, round-trip ✅
- ids: `[8764, 55, 515, 1864, 1655, 783, 1655, 33, 515, 1058, 1655, 11349, 41, 197286, 39, 19983, 515, 417, 515, 46, 41, 11349, 41, 23628, 1058, 33, 515, 939, 18733, 50467, 10762, 32, 417, 515, 46, 41, 19280, 3252, 3152, 1271] ...`
- tokens: `['XT', 'X', 'âĢĻ', 'OL', 'IL', 'ĠY', 'IL', 'B', 'âĢĻ', 'AN', 'IL', 'ĠHE', 'J', 'ĠKON', 'H', 'OB', 'âĢĻ', 'ĠB', 'âĢĻ', 'O', 'J', 'ĠHE', 'J', 'ĠWAY', 'AN', 'B', 'âĢĻ', 'AL', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠB', 'âĢĻ', 'O', 'J', 'ĠAF', 'ROM', 'EX', 'IC'] ...`
- decoded: `XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…`

**DeepSeek-V4-Flash** — 52 tokens, round-trip ✅
- ids: `[53674, 58, 442, 5896, 5868, 894, 5868, 36, 442, 2551, 5868, 21330, 44, 657, 1964, 42, 18535, 442, 406, 442, 124135, 21330, 44, 90861, 2551, 36, 442, 2570, 38915, 34004, 77860, 35, 406, 442, 124135, 26174, 12080, 9022, 2848, 2551] ...`
- tokens: `['XT', 'X', 'âĢĻ', 'OL', 'IL', 'ĠY', 'IL', 'B', 'âĢĻ', 'AN', 'IL', 'ĠHE', 'J', 'ĠK', 'ON', 'H', 'OB', 'âĢĻ', 'ĠB', 'âĢĻ', 'OJ', 'ĠHE', 'J', 'ĠWAY', 'AN', 'B', 'âĢĻ', 'AL', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠB', 'âĢĻ', 'OJ', 'ĠAF', 'ROM', 'EX', 'IC', 'AN'] ...`
- decoded: `XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…`

**GLM-5.2** — 54 tokens, round-trip ✅
- ids: `[9033, 55, 527, 1930, 1715, 809, 1715, 33, 527, 1093, 1715, 11679, 41, 730, 711, 39, 20565, 527, 425, 527, 46, 41, 11679, 41, 24327, 1093, 33, 527, 969, 19281, 51877, 11080, 32, 425, 527, 46, 41, 19847, 3361, 3257] ...`
- tokens: `['XT', 'X', 'âĢĻ', 'OL', 'IL', 'ĠY', 'IL', 'B', 'âĢĻ', 'AN', 'IL', 'ĠHE', 'J', 'ĠK', 'ON', 'H', 'OB', 'âĢĻ', 'ĠB', 'âĢĻ', 'O', 'J', 'ĠHE', 'J', 'ĠWAY', 'AN', 'B', 'âĢĻ', 'AL', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠB', 'âĢĻ', 'O', 'J', 'ĠAF', 'ROM', 'EX'] ...`
- decoded: `XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…`

**Kimi K2.6** — 54 tokens, round-trip ✅
- ids: `[55, 18996, 553, 3210, 2251, 1141, 2251, 33, 553, 1584, 2251, 19697, 41, 1040, 1034, 39, 18664, 553, 509, 553, 46, 41, 19697, 41, 37834, 1584, 33, 553, 1334, 27775, 123744, 28545, 32, 509, 553, 46, 41, 28419, 6572, 3891] ...`
- tokens: `['X', 'TX', 'âĢĻ', 'OL', 'IL', 'ĠY', 'IL', 'B', 'âĢĻ', 'AN', 'IL', 'ĠHE', 'J', 'ĠK', 'ON', 'H', 'OB', 'âĢĻ', 'ĠB', 'âĢĻ', 'O', 'J', 'ĠHE', 'J', 'ĠWAY', 'AN', 'B', 'âĢĻ', 'AL', 'ĠIND', 'Ãį', 'GEN', 'A', 'ĠB', 'âĢĻ', 'O', 'J', 'ĠAF', 'ROM', 'EX'] ...`
- decoded: `XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…`

**NLLB-200** — 59 tokens, round-trip ❌
- ids: `[1158, 248102, 248747, 3, 13786, 15544, 198, 15544, 248158, 3, 3464, 15544, 117190, 248194, 98, 8449, 19928, 248158, 3, 114, 3, 248199, 248194, 117190, 248194, 78075, 248219, 3464, 248158, 3, 7830, 19160, 248091, 249957, 248222, 124533, 114, 3, 248199, 248194] ...`
- tokens: `['▁X', 'T', 'X', '<unk>', 'OL', 'IL', '▁Y', 'IL', 'B', '<unk>', 'AN', 'IL', '▁HE', 'J', '▁K', 'ON', 'HO', 'B', '<unk>', '▁B', '<unk>', 'O', 'J', '▁HE', 'J', '▁WA', 'Y', 'AN', 'B', '<unk>', 'AL', '▁IN', 'D', 'Í', 'G', 'ENA', '▁B', '<unk>', 'O', 'J'] ...`
- decoded: `XTX<unk>OLIL YILB<unk>ANIL HEJ KONHOB<unk> B<unk>OJ HEJ WAYANB<unk>AL INDÍGENA B<unk>OJ AFROMEXICANA…`

**ByT5 (pure byte-level)** — 118 tokens, round-trip ✅
- ids: `[91, 87, 91, 229, 131, 156, 82, 79, 76, 79, 35, 92, 76, 79, 69, 229, 131, 156, 68, 81, 76, 79, 35, 75, 72, 77, 35, 78, 82, 81, 75, 82, 69, 229, 131, 156, 35, 69, 229, 131] ...`
- tokens: `['X', 'T', 'X', 'â', '\x80', '\x99', 'O', 'L', 'I', 'L', ' ', 'Y', 'I', 'L', 'B', 'â', '\x80', '\x99', 'A', 'N', 'I', 'L', ' ', 'H', 'E', 'J', ' ', 'K', 'O', 'N', 'H', 'O', 'B', 'â', '\x80', '\x99', ' ', 'B', 'â', '\x80'] ...`
- decoded: `XTX’OLIL YILB’ANIL HEJ KONHOB’ B’OJ HEJ WAYANB’AL INDÍGENA B’OJ AFROMEXICANAS YULB’AL EMERGENCIA SAN…`

---
### quc — K'iche', Qach'abel

**Source text (first 100 chars):**
> IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…

**Tachiwin (ours)** — 36 tokens, round-trip ✅
- ids: `[4832, 15214, 1226, 9406, 617, 702, 16949, 981, 62895, 3274, 1107, 62895, 975, 5780, 10424, 816, 706, 958, 4669, 31218, 650, 9715, 688, 8669, 2829, 3274, 8233, 1150, 718, 27853, 1566, 549, 801, 917, 721, 1506]`
- tokens: `['IX', '.ĠKu', 'manĠ', 'riĠ', 'laĠ', 'lo', 'qÂ´', 'laj', 'ĠriĠ', 'uw', 'och', 'ĠriĠ', 'ub', 'anik', 'ĠreĠ', 'ech', 'eb', 'Â´', 'alil', 'ĠkÂ´', 'ol', 'bÂ´', 'alĠ', 'rech', 'ĠleĠ', 'uw', 'elĠk', 'iĠch', 'op', 'omĠt', 'aq', 'an', 'aw', 'uj', 'Ġr', 'âĢ¦']`
- decoded: `IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…`

**GPT-2** — 51 tokens, round-trip ✅
- ids: `[10426, 13, 509, 3778, 374, 72, 8591, 2376, 80, 18265, 75, 1228, 374, 72, 334, 86, 5374, 374, 72, 334, 3820, 1134, 302, 304, 2395, 65, 18265, 282, 346, 479, 18265, 349, 65, 18265, 282, 302, 354, 443, 334, 86] ...`
- tokens: `['IX', '.', 'ĠK', 'uman', 'Ġr', 'i', 'Ġla', 'Ġlo', 'q', 'Â´', 'l', 'aj', 'Ġr', 'i', 'Ġu', 'w', 'och', 'Ġr', 'i', 'Ġu', 'ban', 'ik', 'Ġre', 'Ġe', 'che', 'b', 'Â´', 'al', 'il', 'Ġk', 'Â´', 'ol', 'b', 'Â´', 'al', 'Ġre', 'ch', 'Ġle', 'Ġu', 'w'] ...`
- decoded: `IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 47 tokens, round-trip ✅
- ids: `[5511, 13, 735, 7282, 25160, 1208, 781, 80, 29211, 75, 1662, 25160, 577, 1146, 331, 25160, 18393, 276, 1609, 312, 384, 1557, 65, 29211, 278, 321, 597, 29211, 337, 65, 29211, 278, 312, 331, 514, 38443, 301, 20548, 48094, 316] ...`
- tokens: `['IX', '.', ' K', 'uman', ' ri', ' la', ' lo', 'q', '´', 'l', 'aj', ' ri', ' u', 'wo', 'ch', ' ri', ' ub', 'an', 'ik', ' re', ' e', 'che', 'b', '´', 'al', 'il', ' k', '´', 'ol', 'b', '´', 'al', ' re', 'ch', ' le', ' uw', 'el', ' ki', ' chop', 'om'] ...`
- decoded: `IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…`

**GPT-4o / GPT-5.x (o200k_base)** — 42 tokens, round-trip ✅
- ids: `[8996, 13, 658, 9276, 10274, 557, 1445, 80, 14737, 75, 1255, 10274, 337, 79350, 10274, 124894, 507, 322, 168251, 65, 14737, 280, 311, 372, 14737, 340, 65, 14737, 280, 52936, 505, 10911, 296, 3314, 78098, 310, 2868, 91625, 1134, 5848] ...`
- tokens: `['IX', '.', ' K', 'uman', ' ri', ' la', ' lo', 'q', '´', 'l', 'aj', ' ri', ' u', 'woch', ' ri', ' uban', 'ik', ' re', ' eche', 'b', '´', 'al', 'il', ' k', '´', 'ol', 'b', '´', 'al', ' rech', ' le', ' uw', 'el', ' ki', ' chop', 'om', ' ta', 'qan', 'aw', 'uj'] ...`
- decoded: `IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…`

**Gemma 4** — 45 tokens, round-trip ✅
- ids: `[13399, 236761, 751, 6688, 3382, 759, 1510, 236809, 239111, 236752, 1196, 3382, 559, 133906, 3382, 559, 6983, 727, 544, 545, 943, 236763, 239111, 514, 543, 620, 239111, 551, 236763, 239111, 514, 64070, 674, 27836, 535, 5579, 63100, 542, 5787, 236809] ...`
- tokens: `['IX', '.', '▁K', 'uman', '▁ri', '▁la', '▁lo', 'q', '´', 'l', 'aj', '▁ri', '▁u', 'woch', '▁ri', '▁u', 'ban', 'ik', '▁re', '▁e', 'che', 'b', '´', 'al', 'il', '▁k', '´', 'ol', 'b', '´', 'al', '▁rech', '▁le', '▁uw', 'el', '▁ki', '▁chop', 'om', '▁ta', 'q'] ...`
- decoded: `IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…`

**Meta Muse Glimmer** — 43 tokens, round-trip ✅
- ids: `[7258, 26, 590, 9321, 12317, 518, 1090, 93, 23900, 88, 993, 12317, 1093, 101164, 12317, 19391, 151678, 348, 325, 905, 78, 23900, 278, 320, 383, 23900, 337, 78, 23900, 278, 45665, 532, 20310, 301, 7829, 114262, 317, 185690, 270, 1269] ...`
- tokens: `['IX', '.', 'ĠK', 'uman', 'Ġri', 'Ġla', 'Ġlo', 'q', 'Â´', 'l', 'aj', 'Ġri', 'Ġu', 'woch', 'Ġri', 'Ġub', 'anik', 'Ġre', 'Ġe', 'che', 'b', 'Â´', 'al', 'il', 'Ġk', 'Â´', 'ol', 'b', 'Â´', 'al', 'Ġrech', 'Ġle', 'Ġuw', 'el', 'Ġki', 'Ġchop', 'om', 'Ġtaq', 'an', 'aw'] ...`
- decoded: `IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…`

**Mistral Large 3** — 40 tokens, round-trip ❌
- ids: `[10445, 20231, 9176, 7473, 9417, 1113, 1180, 1108, 2146, 45369, 2054, 1331, 1444, 91471, 1552, 2066, 1837, 1098, 1180, 1279, 96839, 1180, 1336, 1098, 1180, 1279, 1273, 1331, 1282, 1117, 35893, 44783, 1484, 1313, 2083, 1113, 1271, 3026, 7657, 1114]`
- tokens: `['IX', '.K', 'uman', 'ril', 'alo', 'q', '´', 'l', 'aj', 'riu', 'wo', 'ch', 'ri', 'uban', 'ik', 'ree', 'che', 'b', '´', 'al', 'ilk', '´', 'ol', 'b', '´', 'al', 're', 'ch', 'le', 'u', 'wel', 'kich', 'op', 'om', 'ta', 'q', 'an', 'aw', 'uj', 'r']`
- decoded: `IX.Kumanrilaloq´lajriuwochriubanikreecheb´alilk´olb´alrechleuwelkichopomtaqanawujr`

**Qwen3.8** — 45 tokens, round-trip ✅
- ids: `[5228, 13, 710, 6913, 23426, 1147, 750, 80, 27199, 75, 1573, 23426, 560, 163670, 23426, 17374, 276, 1524, 311, 378, 1474, 65, 27199, 278, 319, 580, 27199, 335, 65, 27199, 278, 156455, 501, 36108, 300, 19345, 45425, 315, 9171, 80] ...`
- tokens: `['IX', '.', 'ĠK', 'uman', 'Ġri', 'Ġla', 'Ġlo', 'q', 'Â´', 'l', 'aj', 'Ġri', 'Ġu', 'woch', 'Ġri', 'Ġub', 'an', 'ik', 'Ġre', 'Ġe', 'che', 'b', 'Â´', 'al', 'il', 'Ġk', 'Â´', 'ol', 'b', 'Â´', 'al', 'Ġrech', 'Ġle', 'Ġuw', 'el', 'Ġki', 'Ġchop', 'om', 'Ġta', 'q'] ...`
- decoded: `IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…`

**DeepSeek-V4-Flash** — 46 tokens, round-trip ✅
- ids: `[14530, 16, 657, 6288, 9527, 847, 3330, 83, 18636, 78, 1587, 9527, 549, 1015, 348, 9527, 549, 5712, 635, 322, 312, 1034, 68, 18636, 282, 321, 473, 18636, 331, 68, 18636, 282, 118909, 532, 38632, 317, 26191, 70045, 316, 7875] ...`
- tokens: `['IX', '.', 'ĠK', 'uman', 'Ġri', 'Ġla', 'Ġlo', 'q', 'Â´', 'l', 'aj', 'Ġri', 'Ġu', 'wo', 'ch', 'Ġri', 'Ġu', 'ban', 'ik', 'Ġre', 'Ġe', 'che', 'b', 'Â´', 'al', 'il', 'Ġk', 'Â´', 'ol', 'b', 'Â´', 'al', 'Ġrech', 'Ġle', 'Ġuw', 'el', 'Ġki', 'Ġchop', 'om', 'Ġta'] ...`
- decoded: `IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…`

**GLM-5.2** — 45 tokens, round-trip ✅
- ids: `[5396, 13, 730, 7136, 24116, 1187, 775, 80, 28014, 75, 1630, 24116, 575, 142984, 24116, 17883, 276, 1579, 312, 384, 1528, 65, 28014, 278, 321, 595, 28014, 337, 65, 28014, 278, 134356, 512, 37149, 301, 19915, 46704, 316, 9446, 80] ...`
- tokens: `['IX', '.', 'ĠK', 'uman', 'Ġri', 'Ġla', 'Ġlo', 'q', 'Â´', 'l', 'aj', 'Ġri', 'Ġu', 'woch', 'Ġri', 'Ġub', 'an', 'ik', 'Ġre', 'Ġe', 'che', 'b', 'Â´', 'al', 'il', 'Ġk', 'Â´', 'ol', 'b', 'Â´', 'al', 'Ġrech', 'Ġle', 'Ġuw', 'el', 'Ġki', 'Ġchop', 'om', 'Ġta', 'q'] ...`
- decoded: `IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…`

**Kimi K2.6** — 46 tokens, round-trip ✅
- ids: `[4869, 13, 1040, 12430, 14401, 2917, 3706, 80, 36557, 75, 2835, 14401, 389, 1671, 409, 14401, 389, 8828, 2046, 333, 350, 9883, 65, 36557, 283, 334, 718, 36557, 360, 65, 36557, 283, 98864, 655, 121950, 323, 29410, 61776, 329, 17653] ...`
- tokens: `['IX', '.', 'ĠK', 'uman', 'Ġri', 'Ġla', 'Ġlo', 'q', 'Â´', 'l', 'aj', 'Ġri', 'Ġu', 'wo', 'ch', 'Ġri', 'Ġu', 'ban', 'ik', 'Ġre', 'Ġe', 'che', 'b', 'Â´', 'al', 'il', 'Ġk', 'Â´', 'ol', 'b', 'Â´', 'al', 'Ġrech', 'Ġle', 'Ġuw', 'el', 'Ġki', 'Ġchop', 'om', 'Ġta'] ...`
- decoded: `IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…`

**NLLB-200** — 41 tokens, round-trip ❌
- ids: `[77869, 248075, 98, 2439, 570, 82, 437, 248136, 77190, 62890, 570, 19429, 65, 570, 23550, 66, 272, 11910, 515, 77190, 739, 248069, 8, 77190, 93, 248076, 77190, 41, 170386, 96, 78, 8446, 337, 1925, 41699, 15689, 125, 893, 248086, 51] ...`
- tokens: `['▁IX', '.', '▁K', 'uman', '▁ri', '▁la', '▁lo', 'q', '▁́', 'laj', '▁ri', '▁uwo', 'ch', '▁ri', '▁uban', 'ik', '▁re', '▁ech', 'eb', '▁́', 'ali', 'l', '▁k', '▁́', 'ol', 'b', '▁́', 'al', '▁rech', '▁le', '▁u', 'wel', '▁ki', '▁cho', 'pom', '▁taq', 'ana', 'wu', 'j', '▁r'] ...`
- decoded: `IX. Kuman ri la loq ́laj ri uwoch ri ubanik re echeb ́alil k ́olb ́al rech le uwel ki chopom taqanaw…`

**ByT5 (pure byte-level)** — 107 tokens, round-trip ✅
- ids: `[76, 91, 49, 35, 78, 120, 112, 100, 113, 35, 117, 108, 35, 111, 100, 35, 111, 114, 116, 197, 183, 111, 100, 109, 35, 117, 108, 35, 120, 122, 114, 102, 107, 35, 117, 108, 35, 120, 101, 100] ...`
- tokens: `['I', 'X', '.', ' ', 'K', 'u', 'm', 'a', 'n', ' ', 'r', 'i', ' ', 'l', 'a', ' ', 'l', 'o', 'q', 'Â', '´', 'l', 'a', 'j', ' ', 'r', 'i', ' ', 'u', 'w', 'o', 'c', 'h', ' ', 'r', 'i', ' ', 'u', 'b', 'a'] ...`
- decoded: `IX. Kuman ri la loq´laj ri uwoch ri ubanik re echeb´alil k´olb´al rech le uwel ki chopom taqanawuj r…`

---
### klb — Kiliwa

**Source text (first 100 chars):**
> Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…

**Tachiwin (ours)** — 36 tokens, round-trip ✅
- ids: `[4741, 1223, 333, 3361, 898, 27730, 364, 43276, 1464, 3207, 570, 1301, 1173, 3674, 2455, 4141, 16738, 1132, 59595, 282, 828, 3361, 898, 27730, 364, 43276, 1464, 3207, 27926, 711, 43458, 2250, 853, 1049, 314, 1506]`
- tokens: `['As', 'noĠ', 'T', 'uku', 'ip', 'aayĠ', 's', 'mÃ¡k', 'alĠt', 'Ã¡y', 'uĠ', 'Â¡', 'Qu', 'Ã©Ġt', 'rabaj', 'adorĠ', 'esĠm', 'iĠb', 'urro', '!', '.ĠT', 'uku', 'ip', 'aayĠ', 's', 'mÃ¡k', 'alĠt', 'Ã¡y', 'uĠÃ±i', 'eĠt', 'ĠtiĠch', 'aat', 'Ġma', 'ayĠ', 'A', 'âĢ¦']`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

**GPT-2** — 50 tokens, round-trip ✅
- ids: `[1722, 3919, 309, 33263, 541, 64, 323, 895, 6557, 74, 282, 256, 6557, 24767, 1587, 94, 4507, 2634, 491, 397, 1228, 7079, 1658, 21504, 4356, 305, 43179, 309, 33263, 541, 64, 323, 895, 6557, 74, 282, 256, 6557, 24767, 6184] ...`
- tokens: `['As', 'no', 'ĠT', 'uku', 'ip', 'a', 'ay', 'Ġsm', 'Ã¡', 'k', 'al', 'Ġt', 'Ã¡', 'yu', 'ĠÂ', '¡', 'Qu', 'Ã©', 'Ġtr', 'ab', 'aj', 'ador', 'Ġes', 'Ġmi', 'Ġbur', 'ro', '!.', 'ĠT', 'uku', 'ip', 'a', 'ay', 'Ġsm', 'Ã¡', 'k', 'al', 'Ġt', 'Ã¡', 'yu', 'ĠÃ'] ...`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 40 tokens, round-trip ✅
- ids: `[2170, 2201, 350, 36834, 86250, 352, 1554, 1995, 36641, 80684, 41101, 49913, 66806, 39974, 5477, 1560, 9686, 7951, 299, 15725, 350, 36834, 86250, 352, 1554, 1995, 36641, 80684, 41101, 1717, 109, 648, 259, 9165, 13826, 266, 7643, 352, 362, 1981]`
- tokens: `['As', 'no', ' T', 'uku', 'ipa', 'ay', ' sm', 'á', 'kal', ' tá', 'yu', ' ¡', 'Qué', ' trabaj', 'ador', ' es', ' mi', ' bur', 'ro', '!.', ' T', 'uku', 'ipa', 'ay', ' sm', 'á', 'kal', ' tá', 'yu', ' �', '�', 'ie', ' t', ' ti', ' cha', 'at', ' ma', 'ay', ' A', '…']`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

**GPT-4o / GPT-5.x (o200k_base)** — 38 tokens, round-trip ✅
- ids: `[2305, 1750, 353, 13673, 21462, 356, 1765, 22877, 280, 20834, 22504, 24414, 33273, 140895, 878, 3997, 9356, 298, 22683, 353, 13673, 21462, 356, 1765, 22877, 280, 20834, 22504, 47973, 396, 260, 2919, 549, 4284, 831, 356, 355, 1131]`
- tokens: `['As', 'no', ' T', 'uku', 'ipa', 'ay', ' sm', 'ák', 'al', ' tá', 'yu', ' ¡', 'Qué', ' trabajador', ' es', ' mi', ' bur', 'ro', '!.', ' T', 'uku', 'ipa', 'ay', ' sm', 'ák', 'al', ' tá', 'yu', ' ñ', 'ie', ' t', ' ti', ' ch', 'aat', ' ma', 'ay', ' A', '…']`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

**Gemma 4** — 38 tokens, round-trip ✅
- ids: `[2205, 1904, 558, 21860, 47051, 571, 1406, 18213, 514, 13556, 27055, 21764, 24338, 168303, 1115, 3628, 5717, 530, 41463, 558, 21860, 47051, 571, 1406, 18213, 514, 13556, 27055, 131079, 703, 494, 3163, 8700, 502, 3504, 571, 562, 237064]`
- tokens: `['As', 'no', '▁T', 'uku', 'ipa', 'ay', '▁sm', 'ák', 'al', '▁tá', 'yu', '▁¡', 'Qué', '▁trabajador', '▁es', '▁mi', '▁bur', 'ro', '!.', '▁T', 'uku', 'ipa', 'ay', '▁sm', 'ák', 'al', '▁tá', 'yu', '▁ñ', 'ie', '▁t', '▁ti', '▁cha', 'at', '▁ma', 'ay', '▁A', '…']`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

**Meta Muse Glimmer** — 38 tokens, round-trip ✅
- ids: `[2922, 1537, 350, 22392, 38620, 409, 2065, 10389, 278, 24331, 50396, 28754, 23081, 108338, 957, 4049, 10866, 295, 28003, 350, 22392, 38620, 409, 2065, 10389, 278, 24331, 50396, 131440, 389, 260, 8209, 11192, 265, 2228, 409, 352, 1456]`
- tokens: `['As', 'no', 'ĠT', 'uku', 'ipa', 'ay', 'Ġsm', 'Ã¡k', 'al', 'ĠtÃ¡', 'yu', 'ĠÂ¡', 'QuÃ©', 'Ġtrabajador', 'Ġes', 'Ġmi', 'Ġbur', 'ro', '!.', 'ĠT', 'uku', 'ipa', 'ay', 'Ġsm', 'Ã¡k', 'al', 'ĠtÃ¡', 'yu', 'ĠÃ±', 'ie', 'Ġt', 'Ġti', 'Ġcha', 'at', 'Ġma', 'ay', 'ĠA', 'âĢ¦']`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

**Mistral Large 3** — 40 tokens, round-trip ❌
- ids: `[4072, 2649, 1084, 28458, 44507, 2243, 1109, 1225, 1107, 3464, 1225, 105451, 1161, 6605, 1233, 1116, 5988, 2146, 7872, 1109, 114292, 1291, 1033, 6847, 28458, 44507, 2243, 1109, 1225, 1107, 3464, 1225, 105451, 1241, 80337, 1521, 13317, 1831, 1417, 1065]`
- tokens: `['As', 'no', 'T', 'uku', 'ipa', 'ays', 'm', 'á', 'k', 'alt', 'á', 'yu', '¡', 'Qu', 'é', 't', 'rab', 'aj', 'adores', 'm', 'ibur', 'ro', '!', '.T', 'uku', 'ipa', 'ays', 'm', 'á', 'k', 'alt', 'á', 'yu', 'ñ', 'iett', 'ich', 'aat', 'ma', 'ay', 'A']`
- decoded: `AsnoTukuipaaysmákaltáyu¡Quétrabajadoresmiburro!.TukuipaaysmákaltáyuñiettichaatmaayA`

**Qwen3.8** — 38 tokens, round-trip ✅
- ids: `[2053, 2083, 345, 34549, 82212, 347, 1471, 1886, 34366, 76841, 38672, 47180, 63491, 223875, 1477, 9217, 213265, 14918, 345, 34549, 82212, 347, 1471, 1886, 34366, 76841, 38672, 1624, 109, 627, 259, 8717, 13127, 266, 7256, 347, 357, 1873]`
- tokens: `['As', 'no', 'ĠT', 'uku', 'ipa', 'ay', 'Ġsm', 'Ã¡', 'kal', 'ĠtÃ¡', 'yu', 'ĠÂ¡', 'QuÃ©', 'Ġtrabajador', 'Ġes', 'Ġmi', 'Ġburro', '!.', 'ĠT', 'uku', 'ipa', 'ay', 'Ġsm', 'Ã¡', 'kal', 'ĠtÃ¡', 'yu', 'ĠÃ', '±', 'ie', 'Ġt', 'Ġti', 'Ġcha', 'at', 'Ġma', 'ay', 'ĠA', 'âĢ¦']`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

**DeepSeek-V4-Flash** — 39 tokens, round-trip ✅
- ids: `[2991, 3567, 330, 29739, 66676, 386, 1567, 25073, 282, 75146, 41541, 54907, 54570, 49062, 9253, 1650, 4924, 6799, 307, 60215, 330, 29739, 66676, 386, 1567, 25073, 282, 75146, 41541, 110007, 500, 259, 20608, 15782, 268, 5164, 386, 334, 1248]`
- tokens: `['As', 'no', 'ĠT', 'uku', 'ipa', 'ay', 'Ġsm', 'Ã¡k', 'al', 'ĠtÃ¡', 'yu', 'ĠÂ¡', 'QuÃ©', 'Ġtrabaj', 'ador', 'Ġes', 'Ġmi', 'Ġbur', 'ro', '!.', 'ĠT', 'uku', 'ipa', 'ay', 'Ġsm', 'Ã¡k', 'al', 'ĠtÃ¡', 'yu', 'ĠÃ±', 'ie', 'Ġt', 'Ġti', 'Ġcha', 'at', 'Ġma', 'ay', 'ĠA', 'âĢ¦']`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

**GLM-5.2** — 40 tokens, round-trip ✅
- ids: `[2121, 2152, 350, 35555, 84450, 352, 1525, 1953, 35365, 78945, 39782, 48507, 65227, 38666, 5364, 1531, 9493, 7795, 299, 15353, 350, 35555, 84450, 352, 1525, 1953, 35365, 78945, 39782, 1683, 109, 645, 259, 8985, 13508, 266, 7491, 352, 362, 1940]`
- tokens: `['As', 'no', 'ĠT', 'uku', 'ipa', 'ay', 'Ġsm', 'Ã¡', 'kal', 'ĠtÃ¡', 'yu', 'ĠÂ¡', 'QuÃ©', 'Ġtrabaj', 'ador', 'Ġes', 'Ġmi', 'Ġbur', 'ro', '!.', 'ĠT', 'uku', 'ipa', 'ay', 'Ġsm', 'Ã¡', 'kal', 'ĠtÃ¡', 'yu', 'ĠÃ', '±', 'ie', 'Ġt', 'Ġti', 'Ġcha', 'at', 'Ġma', 'ay', 'ĠA', 'âĢ¦']`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

**Kimi K2.6** — 42 tokens, round-trip ✅
- ids: `[3069, 4069, 377, 60620, 88251, 385, 2080, 3187, 36977, 122093, 41791, 155248, 3655, 1941, 74680, 2835, 14593, 4072, 21333, 11179, 307, 40084, 377, 60620, 88251, 385, 2080, 3187, 36977, 122093, 41791, 3648, 109, 1010, 258, 24468, 28833, 266, 14009, 385] ...`
- tokens: `['As', 'no', 'ĠT', 'uku', 'ipa', 'ay', 'Ġsm', 'Ã¡', 'kal', 'ĠtÃ¡', 'yu', 'ĠÂ¡', 'Qu', 'Ã©', 'Ġtrab', 'aj', 'ador', 'Ġes', 'Ġmi', 'Ġbur', 'ro', '!.', 'ĠT', 'uku', 'ipa', 'ay', 'Ġsm', 'Ã¡', 'kal', 'ĠtÃ¡', 'yu', 'ĠÃ', '±', 'ie', 'Ġt', 'Ġti', 'Ġcha', 'at', 'Ġma', 'ay'] ...`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

**NLLB-200** — 36 tokens, round-trip ❌
- ids: `[2167, 464, 51870, 647, 64679, 3804, 3954, 41, 3708, 1928, 8886, 27810, 128750, 6286, 335, 317, 3912, 312, 66373, 51870, 647, 64679, 3804, 3954, 41, 3708, 1928, 2407, 116, 7, 206, 1774, 20, 43211, 70, 284]`
- tokens: `['▁As', 'no', '▁Tuk', 'ui', 'paay', '▁sm', 'ák', 'al', '▁tá', 'yu', '▁¡', 'Qué', '▁trabaj', 'ador', '▁es', '▁mi', '▁bur', 'ro', '!.', '▁Tuk', 'ui', 'paay', '▁sm', 'ák', 'al', '▁tá', 'yu', '▁ñ', 'ie', '▁t', '▁ti', '▁cha', 'at', '▁maay', '▁A', '...']`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

**ByT5 (pure byte-level)** — 110 tokens, round-trip ✅
- ids: `[68, 118, 113, 114, 35, 87, 120, 110, 120, 108, 115, 100, 100, 124, 35, 118, 112, 198, 164, 110, 100, 111, 35, 119, 198, 164, 124, 120, 35, 197, 164, 84, 120, 198, 172, 35, 119, 117, 100, 101] ...`
- tokens: `['A', 's', 'n', 'o', ' ', 'T', 'u', 'k', 'u', 'i', 'p', 'a', 'a', 'y', ' ', 's', 'm', 'Ã', '¡', 'k', 'a', 'l', ' ', 't', 'Ã', '¡', 'y', 'u', ' ', 'Â', '¡', 'Q', 'u', 'Ã', '©', ' ', 't', 'r', 'a', 'b'] ...`
- decoded: `Asno Tukuipaay smákal táyu ¡Qué trabajador es mi burro!. Tukuipaay smákal táyu ñie t ti chaat maay A…`

---
### dih — Kumiai

**Source text (first 100 chars):**
> mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …

**Tachiwin (ours)** — 32 tokens, round-trip ✅
- ids: `[9166, 798, 3172, 714, 680, 2712, 22671, 41644, 19106, 655, 3172, 15760, 4578, 655, 624, 1786, 898, 3186, 20480, 22083, 616, 1786, 898, 3186, 1165, 11487, 570, 1320, 52077, 1317, 548, 1506]`
- tokens: `['mij', 'ach', 'Ġmat', 'Ġch', 'unĠ', 'cha', 'uĠpach', 'achĠj', 'Ġkun', 'ap', 'Ġmat', 'Ġchum', 'Ġcun', 'ap', 'Ġp', 'Ġku', 'ip', 'aiĠ', 'huch', 'Ġjug', 'ak', 'Ġku', 'ip', 'aiĠ', 'car', 'cuar', 'uĠ', 'mat', 'ĠpayĠ', 'pa', 'iĠ', 'âĢ¦']`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

**GPT-2** — 41 tokens, round-trip ✅
- ids: `[76, 2926, 620, 2603, 442, 403, 46901, 279, 620, 620, 474, 479, 403, 499, 2603, 442, 388, 269, 403, 499, 279, 479, 84, 541, 1872, 289, 794, 45808, 461, 479, 84, 541, 1872, 1097, 27399, 11493, 2603, 1414, 279, 1872] ...`
- tokens: `['m', 'ij', 'ach', 'Ġmat', 'Ġch', 'un', 'Ġchau', 'Ġp', 'ach', 'ach', 'Ġj', 'Ġk', 'un', 'ap', 'Ġmat', 'Ġch', 'um', 'Ġc', 'un', 'ap', 'Ġp', 'Ġk', 'u', 'ip', 'ai', 'Ġh', 'uch', 'Ġjug', 'ak', 'Ġk', 'u', 'ip', 'ai', 'Ġcar', 'cu', 'aru', 'Ġmat', 'Ġpay', 'Ġp', 'ai'] ...`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 38 tokens, round-trip ✅
- ids: `[76, 3251, 613, 5634, 523, 359, 523, 2933, 281, 613, 613, 503, 24213, 391, 5634, 523, 372, 272, 359, 391, 281, 37700, 575, 2192, 305, 1412, 23200, 587, 37700, 575, 2192, 75566, 19253, 84, 5634, 2343, 61700, 4696]`
- tokens: `['m', 'ij', 'ach', ' mat', ' ch', 'un', ' ch', 'au', ' p', 'ach', 'ach', ' j', ' kun', 'ap', ' mat', ' ch', 'um', ' c', 'un', 'ap', ' p', ' ku', 'ip', 'ai', ' h', 'uch', ' jug', 'ak', ' ku', 'ip', 'ai', ' carc', 'uar', 'u', ' mat', ' pay', ' pai', ' …']`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

**GPT-4o / GPT-5.x (o200k_base)** — 33 tokens, round-trip ✅
- ids: `[76, 681, 678, 2450, 25055, 129790, 107296, 678, 441, 4157, 403, 2450, 93896, 26052, 403, 275, 2556, 488, 1361, 312, 1182, 18737, 422, 2556, 488, 1361, 1669, 7719, 27201, 2450, 2777, 26390, 3762]`
- tokens: `['m', 'ij', 'ach', ' mat', ' chun', ' chau', ' pach', 'ach', ' j', ' kun', 'ap', ' mat', ' chum', ' cun', 'ap', ' p', ' ku', 'ip', 'ai', ' h', 'uch', ' jug', 'ak', ' ku', 'ip', 'ai', ' car', 'cu', 'aru', ' mat', ' pay', ' pai', ' …']`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

**Gemma 4** — 32 tokens, round-trip ✅
- ids: `[1327, 118568, 1756, 60960, 140801, 187155, 813, 673, 11993, 670, 1756, 173245, 91766, 670, 510, 10115, 760, 1389, 534, 1222, 8029, 628, 10115, 760, 1389, 1295, 7313, 23837, 1756, 2350, 39420, 7881]`
- tokens: `['mi', 'jach', '▁mat', '▁chun', '▁chau', '▁pach', 'ach', '▁j', '▁kun', 'ap', '▁mat', '▁chum', '▁cun', 'ap', '▁p', '▁ku', 'ip', 'ai', '▁h', 'uch', '▁jug', 'ak', '▁ku', 'ip', 'ai', '▁car', 'cu', 'aru', '▁mat', '▁pay', '▁pai', '▁…']`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

**Meta Muse Glimmer** — 34 tokens, round-trip ✅
- ids: `[89, 1170, 680, 2215, 99309, 138681, 186487, 680, 493, 8606, 425, 2215, 522, 369, 80673, 425, 276, 9170, 607, 1128, 327, 1502, 17407, 447, 9170, 607, 1128, 1734, 5952, 30872, 2215, 3514, 42839, 4410]`
- tokens: `['m', 'ij', 'ach', 'Ġmat', 'Ġchun', 'Ġchau', 'Ġpach', 'ach', 'Ġj', 'Ġkun', 'ap', 'Ġmat', 'Ġch', 'um', 'Ġcun', 'ap', 'Ġp', 'Ġku', 'ip', 'ai', 'Ġh', 'uch', 'Ġjug', 'ak', 'Ġku', 'ip', 'ai', 'Ġcar', 'cu', 'aru', 'Ġmat', 'Ġpay', 'Ġpai', 'ĠâĢ¦']`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

**Mistral Large 3** — 33 tokens, round-trip ❌
- ids: `[1109, 2043, 1664, 20957, 8919, 1786, 1112, 1664, 1664, 77529, 1384, 1466, 20957, 1403, 1099, 1384, 2195, 4106, 1586, 2464, 1104, 2399, 38884, 1489, 4106, 44507, 40025, 7296, 1277, 40314, 58356, 1112, 2464]`
- tokens: `['m', 'ij', 'ach', 'match', 'unch', 'au', 'p', 'ach', 'ach', 'jk', 'un', 'ap', 'match', 'um', 'c', 'un', 'app', 'ku', 'ip', 'ai', 'h', 'uch', 'jug', 'ak', 'ku', 'ipa', 'icar', 'cu', 'ar', 'umat', 'pay', 'p', 'ai']`
- decoded: `mijachmatchunchaupachachjkunapmatchumcunappkuipaihuchjugakkuipaicarcuarumatpaypai`

**Qwen3.8** — 36 tokens, round-trip ✅
- ids: `[76, 3071, 595, 5344, 509, 354, 190505, 233633, 595, 492, 22605, 385, 5344, 509, 367, 272, 354, 385, 280, 35390, 558, 2075, 304, 1339, 21696, 570, 35390, 558, 2075, 71932, 18168, 84, 5344, 2216, 58557, 4444]`
- tokens: `['m', 'ij', 'ach', 'Ġmat', 'Ġch', 'un', 'Ġchau', 'Ġpach', 'ach', 'Ġj', 'Ġkun', 'ap', 'Ġmat', 'Ġch', 'um', 'Ġc', 'un', 'ap', 'Ġp', 'Ġku', 'ip', 'ai', 'Ġh', 'uch', 'Ġjug', 'ak', 'Ġku', 'ip', 'ai', 'Ġcarc', 'uar', 'u', 'Ġmat', 'Ġpay', 'Ġpai', 'ĠâĢ¦']`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

**DeepSeek-V4-Flash** — 38 tokens, round-trip ✅
- ids: `[79, 2047, 756, 1781, 537, 371, 537, 1751, 280, 756, 756, 597, 26957, 630, 1781, 537, 395, 274, 371, 630, 280, 25079, 632, 2238, 310, 1444, 15237, 480, 25079, 632, 2238, 1666, 15483, 39344, 1781, 3353, 112377, 5532]`
- tokens: `['m', 'ij', 'ach', 'Ġmat', 'Ġch', 'un', 'Ġch', 'au', 'Ġp', 'ach', 'ach', 'Ġj', 'Ġkun', 'ap', 'Ġmat', 'Ġch', 'um', 'Ġc', 'un', 'ap', 'Ġp', 'Ġku', 'ip', 'ai', 'Ġh', 'uch', 'Ġjug', 'ak', 'Ġku', 'ip', 'ai', 'Ġcar', 'cu', 'aru', 'Ġmat', 'Ġpay', 'Ġpai', 'ĠâĢ¦']`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

**GLM-5.2** — 37 tokens, round-trip ✅
- ids: `[76, 3172, 610, 5517, 521, 359, 130530, 281, 610, 610, 502, 23266, 391, 5517, 521, 372, 272, 359, 391, 281, 36412, 573, 2143, 305, 1387, 22336, 585, 36412, 573, 2143, 73883, 18698, 84, 5517, 2291, 60177, 4593]`
- tokens: `['m', 'ij', 'ach', 'Ġmat', 'Ġch', 'un', 'Ġchau', 'Ġp', 'ach', 'ach', 'Ġj', 'Ġkun', 'ap', 'Ġmat', 'Ġch', 'um', 'Ġc', 'un', 'ap', 'Ġp', 'Ġku', 'ip', 'ai', 'Ġh', 'uch', 'Ġjug', 'ak', 'Ġku', 'ip', 'ai', 'Ġcarc', 'uar', 'u', 'Ġmat', 'Ġpay', 'Ġpai', 'ĠâĢ¦']`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

**Kimi K2.6** — 37 tokens, round-trip ✅
- ids: `[76, 3694, 959, 3271, 650, 445, 118611, 286, 959, 959, 712, 61788, 447, 3271, 650, 451, 100873, 447, 286, 33843, 699, 3217, 324, 2104, 76719, 732, 33843, 699, 3217, 2530, 66, 24180, 84, 3271, 3202, 161945, 13673]`
- tokens: `['m', 'ij', 'ach', 'Ġmat', 'Ġch', 'un', 'Ġchau', 'Ġp', 'ach', 'ach', 'Ġj', 'Ġkun', 'ap', 'Ġmat', 'Ġch', 'um', 'Ġcun', 'ap', 'Ġp', 'Ġku', 'ip', 'ai', 'Ġh', 'uch', 'Ġjug', 'ak', 'Ġku', 'ip', 'ai', 'Ġcar', 'c', 'uar', 'u', 'Ġmat', 'Ġpay', 'Ġpai', 'ĠâĢ¦']`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

**NLLB-200** — 30 tokens, round-trip ❌
- ids: `[317, 197, 65, 601, 7464, 1774, 248068, 15994, 795, 61, 781, 151, 601, 53583, 4953, 151, 17, 4524, 5714, 228007, 81022, 4524, 5714, 2664, 1107, 2933, 601, 4221, 9413, 622]`
- tokens: `['▁mi', 'ja', 'ch', '▁mat', '▁chun', '▁cha', 'u', '▁pach', 'ach', '▁j', '▁kun', 'ap', '▁mat', '▁chum', '▁cun', 'ap', '▁p', '▁kui', 'pai', '▁huch', '▁jugak', '▁kui', 'pai', '▁car', 'cu', 'aru', '▁mat', '▁pay', '▁pai', '▁...']`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[112, 108, 109, 100, 102, 107, 35, 112, 100, 119, 35, 102, 107, 120, 113, 35, 102, 107, 100, 120, 35, 115, 100, 102, 107, 100, 102, 107, 35, 109, 35, 110, 120, 113, 100, 115, 35, 112, 100, 119] ...`
- tokens: `['m', 'i', 'j', 'a', 'c', 'h', ' ', 'm', 'a', 't', ' ', 'c', 'h', 'u', 'n', ' ', 'c', 'h', 'a', 'u', ' ', 'p', 'a', 'c', 'h', 'a', 'c', 'h', ' ', 'j', ' ', 'k', 'u', 'n', 'a', 'p', ' ', 'm', 'a', 't'] ...`
- decoded: `mijach mat chun chau pachach j kunap mat chum cunap p kuipai huch jugak kuipai carcuaru mat pay pai …`

---
### lac — Jach-t'aan

**Source text (first 100 chars):**
> bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …

**Tachiwin (ours)** — 35 tokens, round-trip ✅
- ids: `[33571, 744, 1103, 596, 2474, 744, 3274, 563, 984, 648, 9602, 7096, 1738, 28575, 595, 338, 1738, 3492, 20732, 1509, 364, 3413, 727, 13688, 7521, 63821, 10110, 699, 8711, 29590, 596, 13485, 9602, 539, 1506]`
- tokens: `['bik', 'ob', 'uĠk', 'am', 'sik', 'ob', 'uw', 'es', 'ib', 'ej', 'ĠichĠ', "uĠt'", 'aan', '.ĠRe', 'enĠ', 'Y', 'aan', 'exĠ', "aĠt'", 'aanĠ', 's', 'okĠ', 'us', "a'Ġw", 'aak', 'Ġbik', 'tab', 'arĠ', "aĠk'", 'ataĠk', 'am', 'sÃ¡', 'ĠichĠ', 'aĠ', 'âĢ¦']`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

**GPT-2** — 51 tokens, round-trip ✅
- ids: `[65, 1134, 672, 84, 479, 4105, 1134, 672, 84, 86, 274, 32438, 73, 220, 488, 334, 256, 6, 28340, 13, 797, 268, 26421, 272, 1069, 257, 256, 6, 28340, 264, 482, 514, 64, 6, 2082, 461, 275, 1134, 8658, 283] ...`
- tokens: `['b', 'ik', 'ob', 'u', 'Ġk', 'ams', 'ik', 'ob', 'u', 'w', 'es', 'ibe', 'j', 'Ġ', 'ich', 'Ġu', 'Ġt', "'", 'aan', '.', 'ĠRe', 'en', 'ĠYa', 'an', 'ex', 'Ġa', 'Ġt', "'", 'aan', 'Ġs', 'ok', 'Ġus', 'a', "'", 'Ġwa', 'ak', 'Ġb', 'ik', 'tab', 'ar'] ...`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 45 tokens, round-trip ✅
- ids: `[65, 1609, 677, 84, 597, 4214, 1609, 677, 43210, 288, 24459, 73, 10864, 577, 259, 26248, 276, 13, 1050, 268, 40484, 276, 327, 264, 259, 26248, 276, 84826, 34815, 6, 10667, 587, 38645, 6323, 277, 264, 597, 6, 460, 597] ...`
- tokens: `['b', 'ik', 'ob', 'u', ' k', 'ams', 'ik', 'ob', 'uw', 'es', 'ibe', 'j', ' ich', ' u', ' t', "'a", 'an', '.', ' Re', 'en', ' Ya', 'an', 'ex', ' a', ' t', "'a", 'an', ' sok', ' usa', "'", ' wa', 'ak', ' bik', 'tab', 'ar', ' a', ' k', "'", 'ata', ' k'] ...`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

**GPT-4o / GPT-5.x (o200k_base)** — 44 tokens, round-trip ✅
- ids: `[65, 507, 152614, 372, 2247, 507, 630, 6600, 268, 526, 11497, 4629, 337, 260, 6, 2954, 13, 907, 262, 865, 2954, 490, 261, 260, 6, 2954, 31709, 16827, 6, 3123, 422, 287, 8251, 22395, 261, 372, 6, 546, 372, 2247] ...`
- tokens: `['b', 'ik', 'obu', ' k', 'ams', 'ik', 'ob', 'uw', 'es', 'ib', 'ej', ' ich', ' u', ' t', "'", 'aan', '.', ' Re', 'en', ' Y', 'aan', 'ex', ' a', ' t', "'", 'aan', ' sok', ' usa', "'", ' wa', 'ak', ' b', 'ikt', 'abar', ' a', ' k', "'", 'ata', ' k', 'ams'] ...`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

**Gemma 4** — 43 tokens, round-trip ✅
- ids: `[172212, 113769, 620, 1853, 727, 982, 31417, 507, 748, 16308, 6838, 559, 494, 236789, 9453, 236761, 1276, 501, 895, 9453, 716, 496, 494, 236789, 9453, 45836, 28027, 236789, 6153, 628, 32629, 4823, 516, 496, 620, 236789, 805, 620, 1853, 236898] ...`
- tokens: `['bik', 'obu', '▁k', 'ams', 'ik', 'ob', 'uw', 'es', 'ib', 'ej', '▁ich', '▁u', '▁t', "'", 'aan', '.', '▁Re', 'en', '▁Y', 'aan', 'ex', '▁a', '▁t', "'", 'aan', '▁sok', '▁usa', "'", '▁wa', 'ak', '▁bik', 'tab', 'ar', '▁a', '▁k', "'", 'ata', '▁k', 'ams', 'á'] ...`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[78, 558, 116329, 383, 1491, 558, 619, 8557, 264, 609, 11254, 5780, 1093, 260, 19, 4850, 26, 1061, 263, 939, 4850, 871, 262, 260, 19, 4850, 33995, 36310, 19, 6635, 447, 135582, 6743, 281, 262, 383, 19, 542, 383, 1491] ...`
- tokens: `['b', 'ik', 'obu', 'Ġk', 'ams', 'ik', 'ob', 'uw', 'es', 'ib', 'ej', 'Ġich', 'Ġu', 'Ġt', "'", 'aan', '.', 'ĠRe', 'en', 'ĠY', 'aan', 'ex', 'Ġa', 'Ġt', "'", 'aan', 'Ġsok', 'Ġusa', "'", 'Ġwa', 'ak', 'Ġbik', 'tab', 'ar', 'Ġa', 'Ġk', "'", 'ata', 'Ġk', 'ams'] ...`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

**Mistral Large 3** — 37 tokens, round-trip ❌
- ids: `[1098, 1552, 1724, 2699, 3209, 1552, 1724, 43754, 1264, 1612, 9472, 1521, 1341, 8490, 1271, 36160, 1262, 1089, 9228, 1948, 1269, 8490, 1545, 1662, 17617, 1039, 4761, 1489, 1098, 1552, 8710, 35740, 58211, 1489, 3209, 1225, 36252]`
- tokens: `['b', 'ik', 'ob', 'uk', 'ams', 'ik', 'ob', 'uw', 'es', 'ib', 'ej', 'ich', 'ut', "'a", 'an', '.Re', 'en', 'Y', 'aan', 'ex', 'at', "'a", 'ans', 'ok', 'usa', "'", 'wa', 'ak', 'b', 'ik', 'tab', 'arak', "'at", 'ak', 'ams', 'á', 'icha']`
- decoded: `bikobukamsikobuwesibejichut'aan.ReenYaanexat'aansokusa'waakbiktabarak'atakamsáicha`

**Qwen3.8** — 45 tokens, round-trip ✅
- ids: `[65, 1524, 656, 84, 580, 3986, 1524, 656, 40716, 287, 22814, 73, 10323, 560, 259, 24384, 276, 13, 997, 268, 38079, 276, 325, 264, 259, 24384, 276, 80839, 32598, 6, 10138, 570, 36302, 5999, 277, 264, 580, 6, 450, 580] ...`
- tokens: `['b', 'ik', 'ob', 'u', 'Ġk', 'ams', 'ik', 'ob', 'uw', 'es', 'ibe', 'j', 'Ġich', 'Ġu', 'Ġt', "'a", 'an', '.', 'ĠRe', 'en', 'ĠYa', 'an', 'ex', 'Ġa', 'Ġt', "'a", 'an', 'Ġsok', 'Ġusa', "'", 'Ġwa', 'ak', 'Ġbik', 'tab', 'ar', 'Ġa', 'Ġk', "'", 'ata', 'Ġk'] ...`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[68, 635, 121087, 473, 6916, 635, 924, 18052, 273, 686, 21946, 16363, 549, 259, 9, 9191, 16, 963, 267, 894, 9191, 1289, 260, 259, 9, 9191, 113772, 60724, 9, 8054, 480, 109734, 14278, 287, 260, 473, 9, 918, 473, 6916] ...`
- tokens: `['b', 'ik', 'obu', 'Ġk', 'ams', 'ik', 'ob', 'uw', 'es', 'ib', 'ej', 'Ġich', 'Ġu', 'Ġt', "'", 'aan', '.', 'ĠRe', 'en', 'ĠY', 'aan', 'ex', 'Ġa', 'Ġt', "'", 'aan', 'Ġsok', 'Ġusa', "'", 'Ġwa', 'ak', 'Ġbik', 'tab', 'ar', 'Ġa', 'Ġk', "'", 'ata', 'Ġk', 'ams'] ...`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

**GLM-5.2** — 45 tokens, round-trip ✅
- ids: `[65, 1579, 674, 84, 595, 4122, 1579, 674, 41872, 288, 23484, 73, 10633, 575, 259, 25106, 276, 13, 1032, 268, 39170, 276, 327, 264, 259, 25106, 276, 83036, 33553, 6, 10445, 585, 37350, 6192, 277, 264, 595, 6, 459, 595] ...`
- tokens: `['b', 'ik', 'ob', 'u', 'Ġk', 'ams', 'ik', 'ob', 'uw', 'es', 'ibe', 'j', 'Ġich', 'Ġu', 'Ġt', "'a", 'an', '.', 'ĠRe', 'en', 'ĠYa', 'an', 'ex', 'Ġa', 'Ġt', "'a", 'an', 'Ġsok', 'Ġusa', "'", 'Ġwa', 'ak', 'Ġbik', 'tab', 'ar', 'Ġa', 'Ġk', "'", 'ata', 'Ġk'] ...`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

**Kimi K2.6** — 46 tokens, round-trip ✅
- ids: `[65, 2046, 1031, 84, 718, 6699, 2046, 1031, 43367, 290, 34676, 73, 64442, 389, 258, 6, 47592, 13, 1829, 271, 1141, 47592, 471, 261, 258, 6, 47592, 278, 687, 47315, 6, 15655, 732, 97228, 12784, 287, 261, 718, 6, 663] ...`
- tokens: `['b', 'ik', 'ob', 'u', 'Ġk', 'ams', 'ik', 'ob', 'uw', 'es', 'ibe', 'j', 'Ġich', 'Ġu', 'Ġt', "'", 'aan', '.', 'ĠRe', 'en', 'ĠY', 'aan', 'ex', 'Ġa', 'Ġt', "'", 'aan', 'Ġs', 'ok', 'Ġusa', "'", 'Ġwa', 'ak', 'Ġbik', 'tab', 'ar', 'Ġa', 'Ġk', "'", 'ata'] ...`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

**NLLB-200** — 38 tokens, round-trip ❌
- ids: `[5578, 10637, 1358, 10709, 10637, 125710, 42071, 2979, 78, 7, 248116, 33031, 248075, 1420, 11, 3147, 370, 248153, 9, 7, 248116, 33031, 7024, 4250, 248116, 211865, 5578, 71, 2078, 9, 8, 248116, 258, 1358, 104370, 2979, 9, 622]`
- tokens: `['▁bik', 'obu', '▁kam', 'sik', 'obu', 'wesi', 'bej', '▁ich', '▁u', '▁t', "'", 'aan', '.', '▁Re', 'en', '▁Ya', 'ane', 'x', '▁a', '▁t', "'", 'aan', '▁sok', '▁usa', "'", '▁waak', '▁bik', 'ta', 'bar', '▁a', '▁k', "'", 'ata', '▁kam', 'sá', '▁ich', '▁a', '▁...']`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

**ByT5 (pure byte-level)** — 104 tokens, round-trip ✅
- ids: `[101, 108, 110, 114, 101, 120, 35, 110, 100, 112, 118, 108, 110, 114, 101, 120, 122, 104, 118, 108, 101, 104, 109, 35, 108, 102, 107, 35, 120, 35, 119, 42, 100, 100, 113, 49, 35, 85, 104, 104] ...`
- tokens: `['b', 'i', 'k', 'o', 'b', 'u', ' ', 'k', 'a', 'm', 's', 'i', 'k', 'o', 'b', 'u', 'w', 'e', 's', 'i', 'b', 'e', 'j', ' ', 'i', 'c', 'h', ' ', 'u', ' ', 't', "'", 'a', 'a', 'n', '.', ' ', 'R', 'e', 'e'] ...`
- decoded: `bikobu kamsikobuwesibej ich u t'aan. Reen Yaanex a t'aan sok usa' waak biktabar a k'ata kamsá ich a …`

---
### mam — Qyol Mam, Yol Mam

**Source text (first 100 chars):**
> UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…

**Tachiwin (ours)** — 49 tokens, round-trip ✅
- ids: `[11769, 323, 333, 3241, 7677, 4187, 318, 328, 1517, 1517, 25808, 1022, 327, 2433, 1243, 337, 1022, 1725, 2433, 3955, 7677, 58877, 17690, 2186, 1243, 337, 1062, 319, 13500, 63728, 2186, 52497, 8798, 323, 1062, 323, 20447, 1669, 17690, 5380] ...`
- tokens: `['UU', 'J', 'T', 'UN', 'ĠIN', 'CH', 'E', 'O', 'IN', 'IN', 'ĠTE', 'ĠT', 'N', 'AM', 'ĠI', 'X', 'ĠT', 'AN', 'AM', 'IL', 'ĠIN', 'DÃį', 'GEN', 'AS', 'ĠI', 'X', 'ĠA', 'F', 'ROM', 'EXICAN', 'AS', 'ĠTI', 'BA', 'J', 'ĠA', 'J', 'AĠM', 'ER', 'GEN', 'CI'] ...`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

**GPT-2** — 44 tokens, round-trip ✅
- ids: `[30100, 41, 51, 4944, 3268, 3398, 4720, 1268, 1268, 13368, 29025, 2390, 22631, 309, 1565, 2390, 4146, 24413, 38638, 35353, 1921, 22631, 317, 10913, 2662, 6369, 42710, 1921, 31598, 4339, 41, 25347, 32, 34482, 38, 24181, 3539, 37376, 2043, 1503] ...`
- tokens: `['UU', 'J', 'T', 'UN', 'ĠIN', 'CH', 'EO', 'IN', 'IN', 'ĠTE', 'ĠTN', 'AM', 'ĠIX', 'ĠT', 'AN', 'AM', 'IL', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠIX', 'ĠA', 'FR', 'OM', 'EX', 'ICAN', 'AS', 'ĠTI', 'BA', 'J', 'ĠAJ', 'A', 'ĠMER', 'G', 'ENC', 'IA', 'ĠSAN', 'IT', 'AR'] ...`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 42 tokens, round-trip ✅
- ids: `[87664, 82281, 1899, 18610, 1837, 46, 691, 691, 18793, 32023, 1428, 40812, 350, 1111, 41751, 19877, 53320, 11332, 1950, 40812, 20479, 3442, 3337, 1341, 1111, 1950, 350, 3336, 31694, 34050, 32, 73473, 11332, 34, 5987, 60800, 964, 946, 5987, 54839] ...`
- tokens: `['UU', 'JT', 'UN', ' INC', 'HE', 'O', 'IN', 'IN', ' TE', ' TN', 'AM', ' IX', ' T', 'AN', 'AMIL', ' IND', 'Í', 'GEN', 'AS', ' IX', ' AF', 'ROM', 'EX', 'IC', 'AN', 'AS', ' T', 'IB', 'AJ', ' AJ', 'A', ' MER', 'GEN', 'C', 'IA', ' SAN', 'IT', 'AR', 'IA', ' JA'] ...`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

**GPT-4o / GPT-5.x (o200k_base)** — 38 tokens, round-trip ✅
- ids: `[75833, 120029, 2926, 37525, 2895, 18468, 965, 22734, 43529, 2148, 63112, 148743, 62148, 37642, 8463, 15296, 2158, 63112, 29250, 6443, 3922, 2022, 1499, 2158, 353, 5565, 51979, 355, 38347, 15233, 15296, 173204, 82422, 1468, 118131, 84944, 143514, 1131]`
- tokens: `['UU', 'JT', 'UN', ' INC', 'HE', 'OIN', 'IN', ' TE', ' TN', 'AM', ' IX', ' TAN', 'AMIL', ' IND', 'Í', 'GEN', 'AS', ' IX', ' AF', 'ROM', 'EX', 'IC', 'AN', 'AS', ' T', 'IB', 'AJ', ' A', 'JA', ' MER', 'GEN', 'CIA', ' SAN', 'IT', 'ARIA', ' JA', ' TSA', '…']`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

**Gemma 4** — 39 tokens, round-trip ✅
- ids: `[58565, 87300, 3743, 3247, 2293, 6864, 1204, 1204, 17423, 26493, 1936, 34838, 110245, 1936, 3334, 18524, 238999, 16667, 2371, 34838, 18026, 8177, 2201, 219396, 2371, 43988, 6552, 236863, 562, 32698, 45586, 236823, 43062, 49953, 1768, 130132, 48032, 137303, 237064]`
- tokens: `['UU', 'JT', 'UN', '▁IN', 'CH', 'EO', 'IN', 'IN', '▁TE', '▁TN', 'AM', '▁IX', '▁TAN', 'AM', 'IL', '▁IND', 'Í', 'GEN', 'AS', '▁IX', '▁AF', 'ROM', 'EX', 'ICAN', 'AS', '▁TI', 'BA', 'J', '▁A', 'JA', '▁MER', 'G', 'ENCIA', '▁SAN', 'IT', 'ARIA', '▁JA', '▁TSA', '…']`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

**Meta Muse Glimmer** — 38 tokens, round-trip ✅
- ids: `[54172, 66517, 3092, 3011, 71335, 18788, 952, 20419, 52163, 1964, 42350, 127688, 78603, 47736, 16302, 16776, 2082, 42350, 24477, 6681, 3995, 1899, 1442, 2082, 350, 5302, 30897, 352, 38291, 45793, 16776, 153568, 64004, 1688, 85357, 65441, 176400, 1456]`
- tokens: `['UU', 'JT', 'UN', 'ĠIN', 'CHE', 'OIN', 'IN', 'ĠTE', 'ĠTN', 'AM', 'ĠIX', 'ĠTAN', 'AMIL', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠIX', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠT', 'IB', 'AJ', 'ĠA', 'JA', 'ĠMER', 'GEN', 'CIA', 'ĠSAN', 'IT', 'ARIA', 'ĠJA', 'ĠTSA', 'âĢ¦']`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

**Mistral Large 3** — 48 tokens, round-trip ❌
- ids: `[1085, 1085, 1074, 1084, 8929, 3174, 92929, 24028, 18320, 4321, 3251, 1077, 10445, 12887, 3251, 1077, 9387, 32640, 1205, 19527, 3251, 1083, 10445, 12763, 4755, 5180, 1088, 6048, 1065, 3251, 3074, 1073, 10574, 71794, 1074, 6758, 2794, 1071, 4456, 15466] ...`
- tokens: `['U', 'U', 'J', 'T', 'UN', 'IN', 'CHE', 'OIN', 'INT', 'ET', 'NA', 'M', 'IX', 'TA', 'NA', 'M', 'IL', 'IND', 'Í', 'GE', 'NA', 'S', 'IX', 'AF', 'RO', 'ME', 'X', 'IC', 'A', 'NA', 'ST', 'I', 'BA', 'JA', 'J', 'AM', 'ER', 'G', 'EN', 'CI'] ...`
- decoded: `UUJTUNINCHEOININTETNAMIXTANAMILINDÍGENASIXAFROMEXICANASTIBAJAJAMERGENCIASANITARIAJATSA`

**Qwen3.8** — 39 tokens, round-trip ✅
- ids: `[83574, 78382, 1797, 17579, 1736, 46, 669, 669, 17745, 29908, 1354, 38397, 211652, 39310, 18733, 50467, 10762, 1846, 38397, 19280, 3252, 3152, 1271, 1058, 1846, 345, 3151, 29595, 31857, 32, 69916, 10762, 171786, 57684, 922, 177228, 51937, 76207, 1873]`
- tokens: `['UU', 'JT', 'UN', 'ĠINC', 'HE', 'O', 'IN', 'IN', 'ĠTE', 'ĠTN', 'AM', 'ĠIX', 'ĠTAN', 'AMIL', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠIX', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠT', 'IB', 'AJ', 'ĠAJ', 'A', 'ĠMER', 'GEN', 'CIA', 'ĠSAN', 'IT', 'ARIA', 'ĠJA', 'ĠTSA', 'âĢ¦']`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[74197, 86950, 6901, 51231, 4369, 49, 1922, 1922, 29396, 330, 63883, 38935, 330, 2551, 4130, 5868, 38915, 34004, 77860, 2726, 38935, 26174, 12080, 9022, 2848, 2551, 2726, 57539, 8698, 44, 40514, 35, 63003, 41, 29042, 8305, 77735, 2992, 2271, 8305] ...`
- tokens: `['UU', 'JT', 'UN', 'ĠINC', 'HE', 'O', 'IN', 'IN', 'ĠTE', 'ĠT', 'NAM', 'ĠIX', 'ĠT', 'AN', 'AM', 'IL', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠIX', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠTI', 'BA', 'J', 'ĠAJ', 'A', 'ĠMER', 'G', 'ENC', 'IA', 'ĠSAN', 'IT', 'AR', 'IA'] ...`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

**GLM-5.2** — 41 tokens, round-trip ✅
- ids: `[85845, 80523, 1861, 18090, 1799, 46, 687, 687, 18260, 30797, 1402, 39497, 350, 1093, 40427, 19281, 51877, 11080, 1911, 39497, 19847, 3361, 3257, 1317, 1093, 1911, 350, 3256, 30474, 32793, 32, 71818, 11080, 140338, 59286, 952, 934, 5863, 53382, 78271] ...`
- tokens: `['UU', 'JT', 'UN', 'ĠINC', 'HE', 'O', 'IN', 'IN', 'ĠTE', 'ĠTN', 'AM', 'ĠIX', 'ĠT', 'AN', 'AMIL', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠIX', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠT', 'IB', 'AJ', 'ĠAJ', 'A', 'ĠMER', 'GEN', 'CIA', 'ĠSAN', 'IT', 'AR', 'IA', 'ĠJA', 'ĠTSA'] ...`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

**Kimi K2.6** — 42 tokens, round-trip ✅
- ids: `[94947, 98605, 2751, 26992, 2873, 27282, 890, 34984, 53763, 2102, 57441, 377, 1584, 2102, 2251, 27775, 123744, 28545, 2563, 57441, 28419, 6572, 3891, 1883, 1584, 2563, 377, 4702, 36507, 401, 63915, 11604, 28545, 89134, 108154, 1380, 1286, 10186, 123345, 377] ...`
- tokens: `['UU', 'JT', 'UN', 'ĠINC', 'HE', 'OIN', 'IN', 'ĠTE', 'ĠTN', 'AM', 'ĠIX', 'ĠT', 'AN', 'AM', 'IL', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠIX', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠT', 'IB', 'AJ', 'ĠA', 'JA', 'ĠMER', 'GEN', 'CIA', 'ĠSAN', 'IT', 'AR', 'IA', 'ĠJA', 'ĠT'] ...`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

**NLLB-200** — 51 tokens, round-trip ❌
- ids: `[211558, 248194, 248102, 17340, 19160, 248181, 33660, 248199, 44, 44, 96391, 109, 248098, 10225, 77869, 109, 3464, 10225, 15544, 19160, 248091, 249957, 248222, 7838, 7846, 77869, 70, 51223, 13646, 79715, 12612, 3464, 7846, 75659, 14050, 248194, 70, 76232, 72, 6070] ...`
- tokens: `['▁UU', 'J', 'T', 'UN', '▁IN', 'C', 'HE', 'O', 'IN', 'IN', '▁TE', '▁T', 'N', 'AM', '▁IX', '▁T', 'AN', 'AM', 'IL', '▁IN', 'D', 'Í', 'G', 'EN', 'AS', '▁IX', '▁A', 'FR', 'OM', 'EX', 'IC', 'AN', 'AS', '▁TI', 'BA', 'J', '▁A', 'JA', '▁M', 'ER'] ...`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

**ByT5 (pure byte-level)** — 104 tokens, round-trip ✅
- ids: `[88, 88, 77, 87, 88, 81, 35, 76, 81, 70, 75, 72, 82, 76, 81, 76, 81, 35, 87, 72, 35, 87, 81, 68, 80, 35, 76, 91, 35, 87, 68, 81, 68, 80, 76, 79, 35, 76, 81, 71] ...`
- tokens: `['U', 'U', 'J', 'T', 'U', 'N', ' ', 'I', 'N', 'C', 'H', 'E', 'O', 'I', 'N', 'I', 'N', ' ', 'T', 'E', ' ', 'T', 'N', 'A', 'M', ' ', 'I', 'X', ' ', 'T', 'A', 'N', 'A', 'M', 'I', 'L', ' ', 'I', 'N', 'D'] ...`
- decoded: `UUJTUN INCHEOININ TE TNAM IX TANAMIL INDÍGENAS IX AFROMEXICANAS TIBAJ AJA MERGENCIA SANITARIA JA TSA…`

---
### mat — bot’una

**Source text (first 100 chars):**
> e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…

**Tachiwin (ours)** — 29 tokens, round-trip ✅
- ids: `[16130, 2212, 30727, 910, 31546, 2068, 9840, 56004, 38640, 5762, 44983, 4901, 30727, 860, 780, 22936, 611, 7523, 50898, 1357, 58918, 2068, 365, 61999, 831, 10293, 552, 21372, 38085]`
- tokens: `['e)Ġ', 'Par', 'aĠtar', 'eâĢĻ', 'iniĠm', 'Éĩ', 'xiĠt', 'arepar', 'iĠpu', 'wer', 'awiĠ', 'empres', 'aĠtar', 'ep', 'ati', 'kuent', 'aĠn', 'item', 'jind', 'iĠp', 'iĠtem', 'Éĩ', 't', 'iĠyom', 'uk', 'jaâĢĻ', 'in', 'iĠchâĢĻ', 'aâĢ¦']`
- decoded: `e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…`

**GPT-2** — 50 tokens, round-trip ✅
- ids: `[68, 8, 2547, 64, 256, 533, 447, 247, 5362, 285, 133, 229, 29992, 256, 533, 1845, 72, 47574, 15448, 23368, 795, 79, 14625, 256, 533, 8071, 28643, 29188, 299, 9186, 73, 521, 72, 31028, 2169, 133, 229, 20259, 331, 296] ...`
- tokens: `['e', ')', 'ĠPar', 'a', 'Ġt', 'are', 'âĢ', 'Ļ', 'ini', 'Ġm', 'É', 'ĩ', 'xi', 'Ġt', 'are', 'par', 'i', 'Ġpu', 'wer', 'awi', 'Ġem', 'p', 'resa', 'Ġt', 'are', 'pat', 'iku', 'enta', 'Ġn', 'item', 'j', 'ind', 'i', 'Ġpi', 'Ġtem', 'É', 'ĩ', 'ti', 'Ġy', 'om'] ...`
- decoded: `e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 42 tokens, round-trip ✅
- ids: `[68, 8, 23850, 259, 548, 529, 6729, 296, 133, 229, 11927, 259, 548, 1768, 72, 18757, 6703, 41978, 33864, 259, 548, 4781, 1609, 39452, 308, 1224, 73, 29785, 9115, 1592, 133, 229, 10462, 379, 316, 3178, 5697, 529, 6729, 523] ...`
- tokens: `['e', ')', ' Para', ' t', 'are', '’', 'ini', ' m', '�', '�', 'xi', ' t', 'are', 'par', 'i', ' pu', 'wer', 'awi', ' empresa', ' t', 'are', 'pat', 'ik', 'uenta', ' n', 'item', 'j', 'indi', ' pi', ' tem', '�', '�', 'ti', ' y', 'om', 'uk', 'ja', '’', 'ini', ' ch'] ...`
- decoded: `e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…`

**GPT-4o / GPT-5.x (o200k_base)** — 37 tokens, round-trip ✅
- ids: `[68, 8, 12034, 28093, 438, 2363, 284, 133, 229, 22180, 28093, 169452, 2923, 2670, 26680, 13596, 28093, 8604, 11169, 6483, 297, 2057, 73, 10847, 6404, 1589, 133, 229, 2832, 66998, 1160, 2067, 438, 2363, 549, 11401, 1131]`
- tokens: `['e', ')', ' Para', ' tare', '’', 'ini', ' m', '�', '�', 'xi', ' tare', 'pari', ' pu', 'wer', 'awi', ' empresa', ' tare', 'pat', 'iku', 'enta', ' n', 'item', 'j', 'indi', ' pi', ' tem', '�', '�', 'ti', ' yom', 'uk', 'ja', '’', 'ini', ' ch', '’a', '…']`
- decoded: `e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[236744, 236768, 11865, 59882, 236858, 2818, 520, 439, 373, 5119, 59882, 236758, 980, 6001, 5308, 31418, 20495, 59882, 3164, 20517, 8769, 538, 1582, 236804, 9328, 4604, 1481, 439, 373, 3916, 570, 542, 1490, 2489, 236858, 2818, 677, 236858, 236746, 237064]`
- tokens: `['e', ')', '▁Para', '▁tare', '’', 'ini', '▁m', '<0xC9>', '<0x87>', 'xi', '▁tare', 'p', 'ari', '▁pu', 'wer', 'awi', '▁empresa', '▁tare', 'pat', 'iku', 'enta', '▁n', 'item', 'j', 'indi', '▁pi', '▁tem', '<0xC9>', '<0x87>', 'ti', '▁y', 'om', 'uk', 'ja', '’', 'ini', '▁ch', '’', 'a', '…']`
- decoded: `e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…`

**Meta Muse Glimmer** — 37 tokens, round-trip ✅
- ids: `[81, 21, 12410, 34710, 524, 2529, 287, 144, 229, 16234, 34710, 142452, 2727, 5443, 31700, 14271, 34710, 4478, 17001, 6821, 307, 1869, 86, 13339, 4161, 1443, 144, 229, 2033, 192169, 1036, 2085, 524, 2529, 522, 14258, 1456]`
- tokens: `['e', ')', 'ĠPara', 'Ġtare', 'âĢĻ', 'ini', 'Ġm', 'É', 'ĩ', 'xi', 'Ġtare', 'pari', 'Ġpu', 'wer', 'awi', 'Ġempresa', 'Ġtare', 'pat', 'iku', 'enta', 'Ġn', 'item', 'j', 'indi', 'Ġpi', 'Ġtem', 'É', 'ĩ', 'ti', 'Ġyom', 'uk', 'ja', 'âĢĻ', 'ini', 'Ġch', 'âĢĻa', 'âĢ¦']`
- decoded: `e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…`

**Mistral Large 3** — 33 tokens, round-trip ❌
- ids: `[1101, 1041, 3814, 1633, 66924, 1329, 1120, 38857, 2029, 1586, 1117, 2443, 3026, 5108, 2759, 1633, 1273, 6118, 1552, 11994, 1271, 4157, 1106, 1629, 1586, 4157, 4464, 1121, 1313, 2699, 1106, 1493, 36252]`
- tokens: `['e', ')', 'Par', 'ata', 'rein', 'im', 'x', 'itare', 'par', 'ip', 'u', 'wer', 'aw', 'iem', 'pres', 'ata', 're', 'pat', 'ik', 'uent', 'an', 'item', 'j', 'ind', 'ip', 'item', 'ti', 'y', 'om', 'uk', 'j', 'ain', 'icha']`
- decoded: `e)Paratareinimxitareparipuwerawiempresatarepatikuentanitemjindipitemtiyomukjainicha`

**Qwen3.8** — 39 tokens, round-trip ✅
- ids: `[68, 8, 22272, 161221, 515, 6383, 295, 133, 229, 11329, 161221, 1671, 72, 17714, 6360, 39529, 31678, 161221, 4524, 1524, 37080, 307, 1163, 73, 27746, 8668, 1507, 133, 229, 9945, 374, 315, 3001, 5405, 515, 6383, 509, 38341, 1873]`
- tokens: `['e', ')', 'ĠPara', 'Ġtare', 'âĢĻ', 'ini', 'Ġm', 'É', 'ĩ', 'xi', 'Ġtare', 'par', 'i', 'Ġpu', 'wer', 'awi', 'Ġempresa', 'Ġtare', 'pat', 'ik', 'uenta', 'Ġn', 'item', 'j', 'indi', 'Ġpi', 'Ġtem', 'É', 'ĩ', 'ti', 'Ġy', 'om', 'uk', 'ja', 'âĢĻ', 'ini', 'Ġch', 'âĢĻa', 'âĢ¦']`
- decoded: `e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…`

**DeepSeek-V4-Flash** — 40 tokens, round-trip ✅
- ids: `[71, 11, 25052, 120482, 442, 4981, 292, 136, 232, 8084, 120482, 82, 1035, 11749, 7458, 37026, 51079, 120482, 6060, 16251, 13684, 313, 6813, 76, 19283, 7323, 2059, 136, 232, 9417, 383, 316, 2104, 5154, 442, 4981, 537, 442, 67, 1248]`
- tokens: `['e', ')', 'ĠPara', 'Ġtare', 'âĢĻ', 'ini', 'Ġm', 'É', 'ĩ', 'xi', 'Ġtare', 'p', 'ari', 'Ġpu', 'wer', 'awi', 'Ġempresa', 'Ġtare', 'pat', 'iku', 'enta', 'Ġn', 'item', 'j', 'indi', 'Ġpi', 'Ġtem', 'É', 'ĩ', 'ti', 'Ġy', 'om', 'uk', 'ja', 'âĢĻ', 'ini', 'Ġch', 'âĢĻ', 'a', 'âĢ¦']`
- decoded: `e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…`

**GLM-5.2** — 37 tokens, round-trip ✅
- ids: `[68, 8, 22928, 138760, 527, 6591, 296, 153193, 11659, 138760, 1732, 72, 18227, 6566, 40651, 32611, 138760, 4676, 1579, 38145, 308, 1203, 73, 28583, 8935, 1562, 153193, 10246, 379, 316, 3101, 5580, 527, 6591, 521, 39438, 1940]`
- tokens: `['e', ')', 'ĠPara', 'Ġtare', 'âĢĻ', 'ini', 'Ġm', 'Éĩ', 'xi', 'Ġtare', 'par', 'i', 'Ġpu', 'wer', 'awi', 'Ġempresa', 'Ġtare', 'pat', 'ik', 'uenta', 'Ġn', 'item', 'j', 'indi', 'Ġpi', 'Ġtem', 'Éĩ', 'ti', 'Ġy', 'om', 'uk', 'ja', 'âĢĻ', 'ini', 'Ġch', 'âĢĻa', 'âĢ¦']`
- decoded: `e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[68, 8, 58439, 258, 677, 553, 6978, 300, 133, 229, 12625, 258, 677, 2841, 72, 44021, 11531, 58289, 154705, 258, 677, 17606, 2046, 37274, 64, 326, 2620, 73, 56472, 21029, 7252, 133, 229, 14098, 364, 329, 4756, 8647, 553, 6978] ...`
- tokens: `['e', ')', 'ĠPara', 'Ġt', 'are', 'âĢĻ', 'ini', 'Ġm', 'É', 'ĩ', 'xi', 'Ġt', 'are', 'par', 'i', 'Ġpu', 'wer', 'awi', 'Ġempresa', 'Ġt', 'are', 'pat', 'ik', 'uent', 'a', 'Ġn', 'item', 'j', 'indi', 'Ġpi', 'Ġtem', 'É', 'ĩ', 'ti', 'Ġy', 'om', 'uk', 'ja', 'âĢĻ', 'ini'] ...`
- decoded: `e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…`

**NLLB-200** — 36 tokens, round-trip ❌
- ids: `[23, 248161, 9431, 10897, 3, 294, 6, 3, 1678, 10897, 141086, 1350, 16352, 347, 36296, 10897, 1997, 1421, 2329, 8231, 64, 248086, 4465, 780, 2145, 3, 54, 14373, 101, 197, 3, 294, 228, 3, 248060, 284]`
- tokens: `['▁e', ')', '▁Para', '▁tare', '<unk>', 'ini', '▁m', '<unk>', 'xi', '▁tare', 'pari', '▁pu', 'wera', 'wi', '▁empresa', '▁tare', 'pat', 'iku', 'enta', '▁nit', 'em', 'j', 'indi', '▁pi', '▁tem', '<unk>', 'ti', '▁yom', 'uk', 'ja', '<unk>', 'ini', '▁ch', '<unk>', 'a', '...']`
- decoded: `e) Para tare<unk>ini m<unk>xi tarepari puwerawi empresa tarepatikuenta nitemjindi pi tem<unk>ti yomu…`

**ByT5 (pure byte-level)** — 111 tokens, round-trip ✅
- ids: `[104, 44, 35, 83, 100, 117, 100, 35, 119, 100, 117, 104, 229, 131, 156, 108, 113, 108, 35, 112, 204, 138, 123, 108, 35, 119, 100, 117, 104, 115, 100, 117, 108, 35, 115, 120, 122, 104, 117, 100] ...`
- tokens: `['e', ')', ' ', 'P', 'a', 'r', 'a', ' ', 't', 'a', 'r', 'e', 'â', '\x80', '\x99', 'i', 'n', 'i', ' ', 'm', 'É', '\x87', 'x', 'i', ' ', 't', 'a', 'r', 'e', 'p', 'a', 'r', 'i', ' ', 'p', 'u', 'w', 'e', 'r', 'a'] ...`
- decoded: `e) Para tare’ini mɇxi tarepari puwerawi empresa tarepatikuenta nitemjindi pi temɇti yomukja’ini ch’a…`

---
### yua — Maaya t'aan

**Source text (first 100 chars):**
> Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…

**Tachiwin (ours)** — 26 tokens, round-trip ✅
- ids: `[16502, 17564, 659, 24932, 45204, 959, 12788, 1072, 2332, 4265, 5273, 55378, 597, 39116, 54500, 23720, 639, 21802, 51258, 3774, 2340, 42194, 25712, 55378, 597, 1506]`
- tokens: `['LeĠ', 'Noj', 'Ġl', 'uâĢĻu', 'moâĢĻob', 'oâĢĻ', 'ĠyaanĠ', 'uĠj', 'ets', 'âĢĻt', 'âĢĻan', 'tikoâĢĻob', 'Ġj', 'ejelÃ¡', 'asĠb', 'aâĢĻaloâĢĻob', 'Ġk', 'aĠjach', 'Ġmey', 'ajn', 'akĠ', 'utiaâĢĻalĠ', 'uĠsu', 'tikoâĢĻob', 'Ġj', 'âĢ¦']`
- decoded: `Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…`

**GPT-2** — 61 tokens, round-trip ✅
- ids: `[3123, 1400, 73, 300, 84, 447, 247, 43712, 447, 247, 20391, 447, 247, 21349, 272, 334, 20792, 447, 247, 83, 447, 247, 415, 12125, 447, 247, 672, 11223, 73, 417, 6557, 292, 26605, 447, 247, 7335, 447, 247, 672, 38387] ...`
- tokens: `['Le', 'ĠNo', 'j', 'Ġl', 'u', 'âĢ', 'Ļ', 'umo', 'âĢ', 'Ļ', 'obo', 'âĢ', 'Ļ', 'Ġya', 'an', 'Ġu', 'Ġjets', 'âĢ', 'Ļ', 't', 'âĢ', 'Ļ', 'ant', 'iko', 'âĢ', 'Ļ', 'ob', 'Ġje', 'j', 'el', 'Ã¡', 'as', 'Ġba', 'âĢ', 'Ļ', 'alo', 'âĢ', 'Ļ', 'ob', 'Ġka'] ...`
- decoded: `Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 46 tokens, round-trip ✅
- ids: `[2356, 2360, 73, 25774, 529, 65725, 529, 39619, 529, 13835, 276, 577, 44305, 1431, 529, 519, 24551, 529, 677, 64064, 301, 1995, 300, 13081, 529, 12812, 529, 677, 16909, 503, 613, 757, 88, 1662, 43974, 8791, 689, 529, 278, 577] ...`
- tokens: `['Le', ' No', 'j', ' lu', '’', 'umo', '’', 'obo', '’', ' ya', 'an', ' u', ' jets', '’t', '’', 'ant', 'iko', '’', 'ob', ' jej', 'el', 'á', 'as', ' ba', '’', 'alo', '’', 'ob', ' ka', ' j', 'ach', ' me', 'y', 'aj', 'nak', ' ut', 'ia', '’', 'al', ' u'] ...`
- decoded: `Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…`

**GPT-4o / GPT-5.x (o200k_base)** — 41 tokens, round-trip ✅
- ids: `[2486, 3004, 73, 8620, 438, 21901, 438, 15436, 438, 2289, 270, 337, 83682, 1573, 174432, 7214, 47995, 1264, 28484, 449, 288, 3079, 438, 6527, 47995, 1908, 441, 678, 668, 88, 1255, 25139, 4518, 535, 45224, 337, 38264, 7214, 47995, 441] ...`
- tokens: `['Le', ' No', 'j', ' lu', '’', 'umo', '’', 'obo', '’', ' ya', 'an', ' u', ' jets', '’t', '’ant', 'iko', '’ob', ' je', 'jel', 'á', 'as', ' ba', '’', 'alo', '’ob', ' ka', ' j', 'ach', ' me', 'y', 'aj', 'nak', ' ut', 'ia', '’al', ' u', ' sut', 'iko', '’ob', ' j'] ...`
- decoded: `Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…`

**Gemma 4** — 46 tokens, round-trip ✅
- ids: `[3258, 2301, 236804, 9538, 236858, 36600, 236858, 49958, 236858, 4334, 508, 559, 51635, 236858, 236745, 236858, 638, 11469, 236858, 982, 2185, 23002, 236898, 527, 5394, 236858, 9124, 236858, 982, 5361, 673, 813, 140019, 1196, 16857, 4120, 722, 236858, 514, 559] ...`
- tokens: `['Le', '▁No', 'j', '▁lu', '’', 'umo', '’', 'obo', '’', '▁ya', 'an', '▁u', '▁jets', '’', 't', '’', 'ant', 'iko', '’', 'ob', '▁je', 'jel', 'á', 'as', '▁ba', '’', 'alo', '’', 'ob', '▁ka', '▁j', 'ach', '▁mey', 'aj', 'nak', '▁ut', 'ia', '’', 'al', '▁u'] ...`
- decoded: `Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[2703, 3318, 86, 6708, 524, 27217, 524, 30874, 524, 386, 4850, 1093, 62631, 2705, 114243, 11925, 39863, 18210, 301, 463, 294, 4783, 524, 11774, 39863, 5233, 493, 680, 53915, 993, 11201, 3827, 501, 39523, 1093, 44474, 11925, 39863, 493, 1456]`
- tokens: `['Le', 'ĠNo', 'j', 'Ġlu', 'âĢĻ', 'umo', 'âĢĻ', 'obo', 'âĢĻ', 'Ġy', 'aan', 'Ġu', 'Ġjets', 'âĢĻt', 'âĢĻant', 'iko', 'âĢĻob', 'Ġjej', 'el', 'Ã¡', 'as', 'Ġba', 'âĢĻ', 'alo', 'âĢĻob', 'Ġka', 'Ġj', 'ach', 'Ġmey', 'aj', 'nak', 'Ġut', 'ia', 'âĢĻal', 'Ġu', 'Ġsut', 'iko', 'âĢĻob', 'Ġj', 'âĢ¦']`
- decoded: `Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…`

**Mistral Large 3** — 32 tokens, round-trip ❌
- ids: `[3277, 1078, 3659, 8196, 49569, 1724, 2340, 9228, 1117, 5190, 6383, 8003, 1724, 2548, 16945, 1225, 1288, 4402, 9417, 1724, 79036, 1664, 1804, 1121, 2146, 12318, 1341, 91447, 1374, 1341, 8003, 9152]`
- tokens: `['Le', 'N', 'oj', 'lu', 'umo', 'ob', 'oy', 'aan', 'u', 'jet', 'stant', 'iko', 'ob', 'je', 'jel', 'á', 'as', 'ba', 'alo', 'ob', 'kaj', 'ach', 'me', 'y', 'aj', 'nak', 'ut', 'iaal', 'us', 'ut', 'iko', 'obj']`
- decoded: `LeNojluumooboyaanujetstantikoobjejeláasbaaloobkajachmeyajnakutiaalusutikoobj`

**Qwen3.8** — 45 tokens, round-trip ✅
- ids: `[2229, 2233, 73, 23962, 515, 62442, 515, 37240, 515, 13135, 276, 560, 41780, 1357, 515, 505, 22891, 515, 656, 60841, 300, 1886, 299, 12422, 515, 12169, 515, 656, 16017, 492, 595, 728, 193993, 41455, 8357, 667, 515, 278, 560, 33079] ...`
- tokens: `['Le', 'ĠNo', 'j', 'Ġlu', 'âĢĻ', 'umo', 'âĢĻ', 'obo', 'âĢĻ', 'Ġya', 'an', 'Ġu', 'Ġjets', 'âĢĻt', 'âĢĻ', 'ant', 'iko', 'âĢĻ', 'ob', 'Ġjej', 'el', 'Ã¡', 'as', 'Ġba', 'âĢĻ', 'alo', 'âĢĻ', 'ob', 'Ġka', 'Ġj', 'ach', 'Ġme', 'yaj', 'nak', 'Ġut', 'ia', 'âĢĻ', 'al', 'Ġu', 'Ġsut'] ...`
- decoded: `Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…`

**DeepSeek-V4-Flash** — 47 tokens, round-trip ✅
- ids: `[5019, 3011, 76, 21116, 442, 60124, 442, 46497, 442, 383, 9191, 549, 69541, 442, 86, 442, 479, 14638, 442, 924, 25420, 317, 973, 306, 15489, 442, 17198, 442, 924, 9806, 597, 756, 678, 91, 1587, 45119, 3404, 601, 442, 282] ...`
- tokens: `['Le', 'ĠNo', 'j', 'Ġlu', 'âĢĻ', 'umo', 'âĢĻ', 'obo', 'âĢĻ', 'Ġy', 'aan', 'Ġu', 'Ġjets', 'âĢĻ', 't', 'âĢĻ', 'ant', 'iko', 'âĢĻ', 'ob', 'Ġjej', 'el', 'Ã¡', 'as', 'Ġba', 'âĢĻ', 'alo', 'âĢĻ', 'ob', 'Ġka', 'Ġj', 'ach', 'Ġme', 'y', 'aj', 'nak', 'Ġut', 'ia', 'âĢĻ', 'al'] ...`
- decoded: `Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…`

**GLM-5.2** — 46 tokens, round-trip ✅
- ids: `[2304, 2308, 73, 24667, 527, 64158, 527, 38311, 527, 13517, 276, 575, 42960, 1405, 527, 517, 23565, 527, 674, 62519, 301, 1953, 300, 12783, 527, 12523, 527, 674, 16487, 502, 610, 752, 88, 1630, 42629, 8620, 685, 527, 278, 575] ...`
- tokens: `['Le', 'ĠNo', 'j', 'Ġlu', 'âĢĻ', 'umo', 'âĢĻ', 'obo', 'âĢĻ', 'Ġya', 'an', 'Ġu', 'Ġjets', 'âĢĻt', 'âĢĻ', 'ant', 'iko', 'âĢĻ', 'ob', 'Ġjej', 'el', 'Ã¡', 'as', 'Ġba', 'âĢĻ', 'alo', 'âĢĻ', 'ob', 'Ġka', 'Ġj', 'ach', 'Ġme', 'y', 'aj', 'nak', 'Ġut', 'ia', 'âĢĻ', 'al', 'Ġu'] ...`
- decoded: `Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…`

**Kimi K2.6** — 46 tokens, round-trip ✅
- ids: `[3638, 4415, 73, 46112, 553, 99701, 553, 56287, 553, 21676, 279, 389, 90627, 1639, 553, 632, 28561, 553, 1031, 9361, 75867, 3187, 314, 23163, 553, 18634, 553, 1031, 12859, 712, 959, 1019, 88, 2835, 62782, 8513, 985, 553, 283, 389] ...`
- tokens: `['Le', 'ĠNo', 'j', 'Ġlu', 'âĢĻ', 'umo', 'âĢĻ', 'obo', 'âĢĻ', 'Ġya', 'an', 'Ġu', 'Ġjets', 'âĢĻt', 'âĢĻ', 'ant', 'iko', 'âĢĻ', 'ob', 'Ġje', 'jel', 'Ã¡', 'as', 'Ġba', 'âĢĻ', 'alo', 'âĢĻ', 'ob', 'Ġka', 'Ġj', 'ach', 'Ġme', 'y', 'aj', 'nak', 'Ġut', 'ia', 'âĢĻ', 'al', 'Ġu'] ...`
- decoded: `Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…`

**NLLB-200** — 45 tokens, round-trip ❌
- ids: `[1181, 1135, 248086, 873, 3, 4224, 3, 3444, 3, 220677, 78, 61, 1662, 3, 248065, 3, 4256, 353, 3, 267, 303, 7867, 248140, 32, 161, 3, 558, 3, 267, 99, 18006, 218196, 1043, 31, 78, 7286, 3, 41, 78, 327] ...`
- tokens: `['▁Le', '▁No', 'j', '▁lu', '<unk>', 'umo', '<unk>', 'obo', '<unk>', '▁yaan', '▁u', '▁j', 'ets', '<unk>', 't', '<unk>', 'anti', 'ko', '<unk>', 'ob', '▁je', 'jel', 'á', 'as', '▁ba', '<unk>', 'alo', '<unk>', 'ob', '▁ka', '▁jach', '▁meya', 'jn', 'ak', '▁u', 'tia', '<unk>', 'al', '▁u', '▁su'] ...`
- decoded: `Le Noj lu<unk>umo<unk>obo<unk> yaan u jets<unk>t<unk>antiko<unk>ob jejeláas ba<unk>alo<unk>ob ka jac…`

**ByT5 (pure byte-level)** — 124 tokens, round-trip ✅
- ids: `[79, 104, 35, 81, 114, 109, 35, 111, 120, 229, 131, 156, 120, 112, 114, 229, 131, 156, 114, 101, 114, 229, 131, 156, 35, 124, 100, 100, 113, 35, 120, 35, 109, 104, 119, 118, 229, 131, 156, 119] ...`
- tokens: `['L', 'e', ' ', 'N', 'o', 'j', ' ', 'l', 'u', 'â', '\x80', '\x99', 'u', 'm', 'o', 'â', '\x80', '\x99', 'o', 'b', 'o', 'â', '\x80', '\x99', ' ', 'y', 'a', 'a', 'n', ' ', 'u', ' ', 'j', 'e', 't', 's', 'â', '\x80', '\x99', 't'] ...`
- decoded: `Le Noj lu’umo’obo’ yaan u jets’t’antiko’ob jejeláas ba’alo’ob ka jach meyajnak utia’al u sutiko’ob j…`

---
### mfy — Yorem Nokpo

**Source text (first 100 chars):**
> VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…

**Tachiwin (ours)** — 31 tokens, round-trip ✅
- ids: `[14979, 2658, 1524, 1205, 716, 1252, 15347, 1681, 704, 604, 704, 555, 562, 5052, 8092, 731, 7320, 596, 368, 7715, 29187, 1359, 9800, 4881, 3800, 16233, 782, 12133, 2550, 3275, 1506]`
- tokens: `['VII', '.ĠV', 'II', '.ĠJ', 'um', 'eĠy', 'Ã¶Ġn', 'ook', 'im', 'Ġs', 'im', 'er', 'at', 'aĠbet', 'anaĠn', 'ok', 'ame,Ġ', 'am', 'w', 'amt', 'aĠbetanaĠ', 'oĠk', 'aaĠy', 'awak', 'amat', 'aĠbetan', 'aĠk', 'omi', 'sionĠ', 'jer', 'âĢ¦']`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

**GPT-2** — 41 tokens, round-trip ✅
- ids: `[45529, 13, 19691, 13, 449, 2454, 331, 9101, 299, 566, 320, 985, 263, 1045, 731, 2271, 299, 482, 480, 11, 716, 86, 321, 8326, 731, 2271, 267, 479, 7252, 331, 707, 461, 321, 1045, 731, 2271, 479, 296, 1166, 13665] ...`
- tokens: `['VII', '.', 'ĠVII', '.', 'ĠJ', 'ume', 'Ġy', 'Ã¶', 'Ġn', 'ook', 'im', 'Ġsim', 'er', 'ata', 'Ġbet', 'ana', 'Ġn', 'ok', 'ame', ',', 'Ġam', 'w', 'am', 'ta', 'Ġbet', 'ana', 'Ġo', 'Ġk', 'aa', 'Ġy', 'aw', 'ak', 'am', 'ata', 'Ġbet', 'ana', 'Ġk', 'om', 'ision', 'Ġjer'] ...`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 38 tokens, round-trip ✅
- ids: `[53, 5660, 13, 46069, 13, 622, 3972, 98513, 912, 564, 318, 1675, 261, 460, 1297, 3444, 80833, 373, 11, 1097, 86, 309, 2629, 1297, 3444, 297, 597, 5418, 46772, 587, 309, 460, 1297, 3444, 11129, 1854, 21706, 1981]`
- tokens: `['V', 'II', '.', ' VII', '.', ' J', 'ume', ' yö', ' no', 'ok', 'im', ' sim', 'er', 'ata', ' bet', 'ana', ' nok', 'ame', ',', ' am', 'w', 'am', 'ta', ' bet', 'ana', ' o', ' k', 'aa', ' yaw', 'ak', 'am', 'ata', ' bet', 'ana', ' kom', 'ision', ' jer', '…']`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

**GPT-4o / GPT-5.x (o200k_base)** — 33 tokens, round-trip ✅
- ids: `[151886, 13, 65827, 13, 643, 3095, 178015, 150023, 321, 1845, 259, 546, 1413, 1480, 18727, 444, 11, 939, 43272, 1524, 1413, 1480, 293, 139649, 74894, 34093, 546, 1413, 1480, 3202, 3625, 31605, 1131]`
- tokens: `['VII', '.', ' VII', '.', ' J', 'ume', ' yö', ' nook', 'im', ' sim', 'er', 'ata', ' bet', 'ana', ' nok', 'ame', ',', ' am', 'wam', 'ta', ' bet', 'ana', ' o', ' kaa', ' yaw', 'akam', 'ata', ' bet', 'ana', ' kom', 'ision', ' jer', '…']`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

**Gemma 4** — 33 tokens, round-trip ✅
- ids: `[49386, 236761, 29519, 236761, 730, 2392, 44522, 142396, 548, 1400, 497, 805, 1146, 1925, 42808, 683, 236764, 1006, 106807, 1246, 1146, 1925, 512, 167742, 78840, 29180, 805, 1146, 1925, 5461, 1889, 20856, 237064]`
- tokens: `['VII', '.', '▁VII', '.', '▁J', 'ume', '▁yö', '▁nook', 'im', '▁sim', 'er', 'ata', '▁bet', 'ana', '▁nok', 'ame', ',', '▁am', 'wam', 'ta', '▁bet', 'ana', '▁o', '▁kaa', '▁yaw', 'akam', 'ata', '▁bet', 'ana', '▁kom', 'ision', '▁jer', '…']`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

**Meta Muse Glimmer** — 36 tokens, round-trip ✅
- ids: `[83015, 26, 40007, 26, 605, 2294, 135297, 916, 599, 324, 1588, 258, 542, 1275, 2089, 34238, 456, 24, 1045, 99, 316, 1237, 1275, 2089, 289, 5233, 77, 91618, 71950, 542, 1275, 2089, 3731, 2426, 51564, 1456]`
- tokens: `['VII', '.', 'ĠVII', '.', 'ĠJ', 'ume', 'ĠyÃ¶', 'Ġno', 'ok', 'im', 'Ġsim', 'er', 'ata', 'Ġbet', 'ana', 'Ġnok', 'ame', ',', 'Ġam', 'w', 'am', 'ta', 'Ġbet', 'ana', 'Ġo', 'Ġka', 'a', 'Ġyaw', 'akam', 'ata', 'Ġbet', 'ana', 'Ġkom', 'ision', 'Ġjer', 'âĢ¦']`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

**Mistral Large 3** — 33 tokens, round-trip ❌
- ids: `[56679, 14392, 3022, 13028, 1403, 3566, 1246, 2649, 1662, 12006, 7774, 1269, 11377, 22900, 1662, 1509, 1044, 1325, 1119, 1325, 8710, 1304, 3088, 16944, 1417, 3026, 1489, 35687, 11377, 78401, 1313, 2909, 8845]`
- tokens: `['VII', '.V', 'II', '.J', 'um', 'ey', 'ö', 'no', 'ok', 'ims', 'imer', 'at', 'abet', 'anan', 'ok', 'ame', ',', 'am', 'w', 'am', 'tab', 'et', 'ana', 'oka', 'ay', 'aw', 'ak', 'amat', 'abet', 'anak', 'om', 'ision', 'jer']`
- decoded: `VII.VII.Jumeyönookimsimeratabetananokame,amwamtabetanaokaayawakamatabetanakomisionjer`

**Qwen3.8** — 37 tokens, round-trip ✅
- ids: `[231194, 13, 43469, 13, 604, 3754, 94053, 874, 547, 316, 1586, 261, 450, 1229, 3253, 76987, 368, 11, 1044, 86, 308, 2481, 1229, 3253, 296, 580, 5137, 44151, 570, 308, 450, 1229, 3253, 10572, 1753, 20387, 1873]`
- tokens: `['VII', '.', 'ĠVII', '.', 'ĠJ', 'ume', 'ĠyÃ¶', 'Ġno', 'ok', 'im', 'Ġsim', 'er', 'ata', 'Ġbet', 'ana', 'Ġnok', 'ame', ',', 'Ġam', 'w', 'am', 'ta', 'Ġbet', 'ana', 'Ġo', 'Ġk', 'aa', 'Ġyaw', 'ak', 'am', 'ata', 'Ġbet', 'ana', 'Ġkom', 'ision', 'Ġjer', 'âĢ¦']`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

**DeepSeek-V4-Flash** — 39 tokens, round-trip ✅
- ids: `[70000, 16, 33003, 16, 552, 3041, 383, 2061, 313, 854, 328, 1566, 264, 918, 1106, 3393, 313, 633, 691, 14, 1030, 89, 356, 2568, 1106, 3393, 277, 473, 7478, 383, 115468, 356, 918, 1106, 3393, 7663, 1969, 60561, 1248]`
- tokens: `['VII', '.', 'ĠVII', '.', 'ĠJ', 'ume', 'Ġy', 'Ã¶', 'Ġn', 'ook', 'im', 'Ġsim', 'er', 'ata', 'Ġbet', 'ana', 'Ġn', 'ok', 'ame', ',', 'Ġam', 'w', 'am', 'ta', 'Ġbet', 'ana', 'Ġo', 'Ġk', 'aa', 'Ġy', 'awak', 'am', 'ata', 'Ġbet', 'ana', 'Ġkom', 'ision', 'Ġjer', 'âĢ¦']`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

**GLM-5.2** — 38 tokens, round-trip ✅
- ids: `[53, 5543, 13, 44704, 13, 619, 3885, 96594, 902, 562, 318, 1643, 261, 459, 1274, 3362, 79092, 373, 11, 1079, 86, 309, 2565, 1274, 3362, 297, 595, 5305, 45402, 585, 309, 459, 1274, 3362, 10885, 1816, 20983, 1940]`
- tokens: `['V', 'II', '.', 'ĠVII', '.', 'ĠJ', 'ume', 'ĠyÃ¶', 'Ġno', 'ok', 'im', 'Ġsim', 'er', 'ata', 'Ġbet', 'ana', 'Ġnok', 'ame', ',', 'Ġam', 'w', 'am', 'ta', 'Ġbet', 'ana', 'Ġo', 'Ġk', 'aa', 'Ġyaw', 'ak', 'am', 'ata', 'Ġbet', 'ana', 'Ġkom', 'ision', 'Ġjer', 'âĢ¦']`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

**Kimi K2.6** — 39 tokens, round-trip ✅
- ids: `[53, 8104, 13, 82433, 13, 901, 5950, 364, 5954, 133720, 348, 2177, 262, 663, 1805, 5060, 326, 687, 498, 11, 1491, 86, 336, 4458, 1805, 5060, 298, 718, 7028, 84632, 732, 336, 663, 1805, 5060, 21119, 3806, 37963, 4635]`
- tokens: `['V', 'II', '.', 'ĠVII', '.', 'ĠJ', 'ume', 'Ġy', 'Ã¶', 'Ġnook', 'im', 'Ġsim', 'er', 'ata', 'Ġbet', 'ana', 'Ġn', 'ok', 'ame', ',', 'Ġam', 'w', 'am', 'ta', 'Ġbet', 'ana', 'Ġo', 'Ġk', 'aa', 'Ġyaw', 'ak', 'am', 'ata', 'Ġbet', 'ana', 'Ġkom', 'ision', 'Ġjer', 'âĢ¦']`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

**NLLB-200** — 34 tokens, round-trip ❌
- ids: `[56072, 248075, 56072, 248075, 156, 2244, 51780, 254, 91, 75, 4582, 14, 258, 1211, 125, 3833, 1114, 248079, 259, 8319, 71, 1211, 125, 26, 12750, 160, 3301, 9577, 1211, 125, 607, 7750, 10517, 284]`
- tokens: `['▁VII', '.', '▁VII', '.', '▁J', 'ume', '▁yö', '▁no', 'ok', 'im', '▁sim', 'er', 'ata', '▁bet', 'ana', '▁nok', 'ame', ',', '▁am', 'wam', 'ta', '▁bet', 'ana', '▁o', '▁kaa', '▁ya', 'wak', 'amata', '▁bet', 'ana', '▁kom', 'ision', '▁jer', '...']`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

**ByT5 (pure byte-level)** — 104 tokens, round-trip ✅
- ids: `[89, 76, 76, 49, 35, 89, 76, 76, 49, 35, 77, 120, 112, 104, 35, 124, 198, 185, 35, 113, 114, 114, 110, 108, 112, 35, 118, 108, 112, 104, 117, 100, 119, 100, 35, 101, 104, 119, 100, 113] ...`
- tokens: `['V', 'I', 'I', '.', ' ', 'V', 'I', 'I', '.', ' ', 'J', 'u', 'm', 'e', ' ', 'y', 'Ã', '¶', ' ', 'n', 'o', 'o', 'k', 'i', 'm', ' ', 's', 'i', 'm', 'e', 'r', 'a', 't', 'a', ' ', 'b', 'e', 't', 'a', 'n'] ...`
- decoded: `VII. VII. Jume yö nookim simerata betana nokame, amwamta betana o kaa yawakamata betana komision jer…`

---
### maz — Jñatjo

**Source text (first 100 chars):**
> Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…

**Tachiwin (ours)** — 33 tokens, round-trip ✅
- ids: `[8820, 41988, 61748, 11253, 361, 6898, 644, 363, 1340, 750, 712, 648, 548, 57419, 6600, 4359, 13151, 20624, 5882, 2449, 1656, 50910, 7855, 1022, 19984, 24326, 852, 418, 398, 3764, 15300, 36862, 1506]`
- tokens: `['NuĠ', 'TribunalĠ', 'raĠp', 'eÌ·', 'p', 'jiĠ', 'aĠt', 'r', 'ji', 'iĠt', 'ex', 'ej', 'iĠ', 'oĠkj', 'aĠmb', 'ots', 'âĢĻib', 'âĢĻond', 'o.ĠN', 'uĠnd', 'amb', 'ongu', 'muÌ·', 'ĠT', 'ribunalĠ', 'raĠm', 'be', 'Ì', '¸', "s'", "iĠk'", 'oĠdy', 'âĢ¦']`
- decoded: `Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…`

**GPT-2** — 51 tokens, round-trip ✅
- ids: `[45, 84, 31189, 2179, 613, 136, 115, 79, 7285, 257, 491, 73, 4178, 573, 27705, 7285, 267, 479, 6592, 285, 42478, 447, 247, 571, 447, 247, 22311, 13, 21733, 299, 67, 4131, 506, 388, 84, 136, 115, 31189, 2179, 285] ...`
- tokens: `['N', 'u', 'ĠTribunal', 'Ġra', 'Ġpe', 'Ì', '·', 'p', 'ji', 'Ġa', 'Ġtr', 'j', 'ii', 'Ġte', 'xe', 'ji', 'Ġo', 'Ġk', 'ja', 'Ġm', 'bots', 'âĢ', 'Ļ', 'ib', 'âĢ', 'Ļ', 'ondo', '.', 'ĠNu', 'Ġn', 'd', 'amb', 'ong', 'um', 'u', 'Ì', '·', 'ĠTribunal', 'Ġra', 'Ġm'] ...`
- decoded: `Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 44 tokens, round-trip ✅
- ids: `[61435, 58071, 15473, 1069, 136, 115, 79, 7910, 264, 490, 73, 3893, 23984, 68, 7910, 297, 597, 5697, 10221, 2469, 529, 581, 529, 36071, 13, 33424, 15953, 3042, 647, 84309, 136, 115, 58071, 15473, 296, 1395, 136, 116, 82, 63650] ...`
- tokens: `['Nu', ' Tribunal', ' ra', ' pe', '�', '�', 'p', 'ji', ' a', ' tr', 'j', 'ii', ' tex', 'e', 'ji', ' o', ' k', 'ja', ' mb', 'ots', '’', 'ib', '’', 'ondo', '.', ' Nu', ' nd', 'amb', 'ong', 'umu', '�', '�', ' Tribunal', ' ra', ' m', 'be', '�', '�', 's', "'i"] ...`
- decoded: `Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…`

**GPT-4o / GPT-5.x (o200k_base)** — 42 tokens, round-trip ✅
- ids: `[36273, 43087, 4409, 1045, 136, 115, 79, 4133, 261, 498, 73, 3573, 23922, 68, 4133, 293, 372, 2067, 9325, 2677, 57935, 438, 26946, 13, 18880, 5914, 1855, 705, 18752, 136, 115, 43087, 4409, 77902, 136, 116, 82, 25411, 372, 43458] ...`
- tokens: `['Nu', ' Tribunal', ' ra', ' pe', '�', '�', 'p', 'ji', ' a', ' tr', 'j', 'ii', ' tex', 'e', 'ji', ' o', ' k', 'ja', ' mb', 'ots', '’ib', '’', 'ondo', '.', ' Nu', ' nd', 'amb', 'ong', 'umu', '�', '�', ' Tribunal', ' ra', ' mbe', '�', '�', 's', "'i", ' k', "'o"] ...`
- decoded: `Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…`

**Gemma 4** — 43 tokens, round-trip ✅
- ids: `[43868, 52847, 1459, 1022, 246293, 236758, 5573, 496, 719, 236804, 3436, 494, 20546, 5573, 512, 620, 2489, 19661, 1498, 236858, 748, 236858, 17897, 236761, 18446, 19783, 1525, 797, 31828, 246293, 52847, 1459, 520, 1553, 245107, 236751, 236789, 236747, 620, 236789] ...`
- tokens: `['Nu', '▁Tribunal', '▁ra', '▁pe', '̷', 'p', 'ji', '▁a', '▁tr', 'j', 'ii', '▁t', 'exe', 'ji', '▁o', '▁k', 'ja', '▁mb', 'ots', '’', 'ib', '’', 'ondo', '.', '▁Nu', '▁nd', 'amb', 'ong', 'umu', '̷', '▁Tribunal', '▁ra', '▁m', 'be', '̸', 's', "'", 'i', '▁k', "'"] ...`
- decoded: `Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[40246, 31705, 1288, 1382, 147, 128, 92, 3600, 262, 531, 86, 2778, 24684, 81, 3600, 289, 383, 2085, 11157, 3347, 524, 609, 524, 28544, 26, 22688, 13357, 1859, 705, 19464, 147, 128, 31705, 1288, 287, 1264, 147, 129, 95, 38140] ...`
- tokens: `['Nu', 'ĠTribunal', 'Ġra', 'Ġpe', 'Ì', '·', 'p', 'ji', 'Ġa', 'Ġtr', 'j', 'ii', 'Ġtex', 'e', 'ji', 'Ġo', 'Ġk', 'ja', 'Ġmb', 'ots', 'âĢĻ', 'ib', 'âĢĻ', 'ondo', '.', 'ĠNu', 'Ġnd', 'amb', 'ong', 'umu', 'Ì', '·', 'ĠTribunal', 'Ġra', 'Ġm', 'be', 'Ì', '¸', 's', "'i"] ...`
- decoded: `Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…`

**Mistral Large 3** — 33 tokens, round-trip ❌
- ids: `[69249, 1084, 8376, 23114, 118505, 1112, 5297, 47957, 5297, 1752, 1120, 9472, 1655, 89773, 2589, 3862, 1612, 28029, 8787, 2042, 2589, 1706, 27786, 1084, 8376, 23114, 1114, 2589, 1264, 1039, 1552, 1039, 2659]`
- tokens: `['Nu', 'T', 'rib', 'unal', 'rape', 'p', 'ji', 'atr', 'ji', 'ite', 'x', 'ej', 'io', 'kj', 'amb', 'ots', 'ib', 'ondo', '.N', 'und', 'amb', 'ong', 'umu', 'T', 'rib', 'unal', 'r', 'amb', 'es', "'", 'ik', "'", 'ody']`
- decoded: `NuTribunalrapepjiatrjiitexejiokjambotsibondo.NundambongumuTribunalrambes'ik'ody`

**Qwen3.8** — 44 tokens, round-trip ✅
- ids: `[58300, 55066, 14681, 1016, 136, 115, 79, 7508, 264, 479, 73, 3680, 22391, 68, 7508, 296, 580, 5405, 9720, 2333, 515, 564, 515, 33814, 13, 31257, 15124, 2874, 626, 80338, 136, 115, 55066, 14681, 295, 1323, 136, 116, 82, 60443] ...`
- tokens: `['Nu', 'ĠTribunal', 'Ġra', 'Ġpe', 'Ì', '·', 'p', 'ji', 'Ġa', 'Ġtr', 'j', 'ii', 'Ġtex', 'e', 'ji', 'Ġo', 'Ġk', 'ja', 'Ġmb', 'ots', 'âĢĻ', 'ib', 'âĢĻ', 'ondo', '.', 'ĠNu', 'Ġnd', 'amb', 'ong', 'umu', 'Ì', '·', 'ĠTribunal', 'Ġra', 'Ġm', 'be', 'Ì', '¸', 's', "'i"] ...`
- decoded: `Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[79203, 45112, 1163, 1098, 139, 118, 82, 7063, 260, 841, 76, 4268, 823, 38190, 7063, 277, 473, 5154, 37389, 3153, 442, 686, 442, 25037, 16, 42104, 39350, 2668, 700, 77502, 139, 118, 45112, 1163, 292, 2304, 139, 119, 85, 67394] ...`
- tokens: `['Nu', 'ĠTribunal', 'Ġra', 'Ġpe', 'Ì', '·', 'p', 'ji', 'Ġa', 'Ġtr', 'j', 'ii', 'Ġte', 'xe', 'ji', 'Ġo', 'Ġk', 'ja', 'Ġmb', 'ots', 'âĢĻ', 'ib', 'âĢĻ', 'ondo', '.', 'ĠNu', 'Ġnd', 'amb', 'ong', 'umu', 'Ì', '·', 'ĠTribunal', 'Ġra', 'Ġm', 'be', 'Ì', '¸', 's', "'i"] ...`
- decoded: `Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…`

**GLM-5.2** — 41 tokens, round-trip ✅
- ids: `[59915, 56588, 15110, 1051, 151511, 79, 7754, 264, 489, 73, 3808, 23049, 68, 7754, 297, 595, 5580, 10011, 2412, 527, 579, 527, 34797, 13, 32179, 15569, 2969, 644, 82520, 151511, 56588, 15110, 296, 1371, 151512, 82, 62110, 595, 92689, 13946] ...`
- tokens: `['Nu', 'ĠTribunal', 'Ġra', 'Ġpe', 'Ì·', 'p', 'ji', 'Ġa', 'Ġtr', 'j', 'ii', 'Ġtex', 'e', 'ji', 'Ġo', 'Ġk', 'ja', 'Ġmb', 'ots', 'âĢĻ', 'ib', 'âĢĻ', 'ondo', '.', 'ĠNu', 'Ġnd', 'amb', 'ong', 'umu', 'Ì·', 'ĠTribunal', 'Ġra', 'Ġm', 'be', 'Ì¸', 's', "'i", 'Ġk', "'o", 'Ġdy'] ...`
- decoded: `Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…`

**Kimi K2.6** — 44 tokens, round-trip ✅
- ids: `[73794, 97164, 5011, 1557, 136, 115, 79, 15799, 261, 630, 73, 6538, 32261, 68, 15799, 298, 718, 8647, 26258, 3986, 553, 782, 553, 62870, 13, 57411, 19997, 5148, 886, 74690, 136, 115, 97164, 5011, 300, 2879, 136, 116, 82, 90697] ...`
- tokens: `['Nu', 'ĠTribunal', 'Ġra', 'Ġpe', 'Ì', '·', 'p', 'ji', 'Ġa', 'Ġtr', 'j', 'ii', 'Ġtex', 'e', 'ji', 'Ġo', 'Ġk', 'ja', 'Ġmb', 'ots', 'âĢĻ', 'ib', 'âĢĻ', 'ondo', '.', 'ĠNu', 'Ġnd', 'amb', 'ong', 'umu', 'Ì', '·', 'ĠTribunal', 'Ġra', 'Ġm', 'be', 'Ì', '¸', 's', "'i"] ...`
- decoded: `Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…`

**NLLB-200** — 40 tokens, round-trip ❌
- ids: `[3615, 56811, 409, 628, 3, 248077, 320, 9, 296, 25377, 172, 3421, 320, 26, 8, 197, 1473, 3798, 3, 421, 3, 3389, 248075, 3615, 490, 183205, 1418, 3, 56811, 409, 10315, 3, 248066, 248116, 248062, 8, 248116, 248064, 4014, 284]`
- tokens: `['▁Nu', '▁Tribunal', '▁ra', '▁pe', '<unk>', 'p', 'ji', '▁a', '▁tr', 'jii', '▁te', 'xe', 'ji', '▁o', '▁k', 'ja', '▁mb', 'ots', '<unk>', 'ib', '<unk>', 'ondo', '.', '▁Nu', '▁nd', 'ambong', 'umu', '<unk>', '▁Tribunal', '▁ra', '▁mbe', '<unk>', 's', "'", 'i', '▁k', "'", 'o', '▁dy', '...']`
- decoded: `Nu Tribunal ra pe<unk>pji a trjii texeji o kja mbots<unk>ib<unk>ondo. Nu ndambongumu<unk> Tribunal r…`

**ByT5 (pure byte-level)** — 110 tokens, round-trip ✅
- ids: `[81, 120, 35, 87, 117, 108, 101, 120, 113, 100, 111, 35, 117, 100, 35, 115, 104, 207, 186, 115, 109, 108, 35, 100, 35, 119, 117, 109, 108, 108, 35, 119, 104, 123, 104, 109, 108, 35, 114, 35] ...`
- tokens: `['N', 'u', ' ', 'T', 'r', 'i', 'b', 'u', 'n', 'a', 'l', ' ', 'r', 'a', ' ', 'p', 'e', 'Ì', '·', 'p', 'j', 'i', ' ', 'a', ' ', 't', 'r', 'j', 'i', 'i', ' ', 't', 'e', 'x', 'e', 'j', 'i', ' ', 'o', ' '] ...`
- decoded: `Nu Tribunal ra pe̷pji a trjii texeji o kja mbots’ib’ondo. Nu ndambongumu̷ Tribunal ra mbe̸s'i k'o dy…`

---
### mmc — Jñatjo

**Source text (first 100 chars):**
> Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…

**Tachiwin (ours)** — 40 tokens, round-trip ✅
- ids: `[337, 567, 4152, 597, 3237, 8955, 13065, 2718, 548, 2037, 729, 1034, 43347, 4585, 2344, 16772, 7829, 2257, 16081, 1143, 1237, 13412, 729, 23828, 13412, 713, 363, 22619, 4152, 2786, 4152, 355, 15300, 820, 3799, 34407, 4152, 542, 625, 1506]`
- tokens: `['X', 'or', 'Ã»', 'Ġj', 'Ã±i', 'iĠN', "uĠk'", 'oĠr', 'iĠ', 'sig', 'oj', 'iĠy', 'oĠjÃ±', 'atr', 'joĠ', 'Tex', 'eĠinĠ', 'dy', 'oju', 'iĠr', 'iĠÃ±', 'atj', 'oj', 'iĠjÃ±', 'atj', 'o,Ġ', 'r', "iĠb'", 'Ã»', "b'", 'Ã»', 'j', "iĠk'", 'aĠx', 'oÃ±', 'ijom', 'Ã»', ',Ġ', 'ri', 'âĢ¦']`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

**GPT-2** — 62 tokens, round-trip ✅
- ids: `[55, 273, 42324, 474, 12654, 4178, 21733, 479, 6, 78, 374, 72, 264, 14031, 7285, 27406, 474, 12654, 265, 81, 7639, 3567, 68, 287, 288, 8226, 73, 9019, 374, 72, 6184, 109, 265, 7639, 7285, 474, 12654, 265, 7639, 11] ...`
- tokens: `['X', 'or', 'Ã»', 'Ġj', 'Ã±', 'ii', 'ĠNu', 'Ġk', "'", 'o', 'Ġr', 'i', 'Ġs', 'igo', 'ji', 'Ġyo', 'Ġj', 'Ã±', 'at', 'r', 'jo', 'ĠTex', 'e', 'Ġin', 'Ġd', 'yo', 'j', 'ui', 'Ġr', 'i', 'ĠÃ', '±', 'at', 'jo', 'ji', 'Ġj', 'Ã±', 'at', 'jo', ','] ...`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 53 tokens, round-trip ✅
- ids: `[55, 269, 30872, 503, 5771, 3893, 33424, 597, 94572, 25160, 274, 7992, 7910, 30596, 503, 5771, 62078, 7453, 32568, 68, 304, 14282, 21963, 2005, 25160, 1717, 109, 266, 7453, 7910, 503, 5771, 266, 7453, 11, 25160, 293, 6, 30872, 65] ...`
- tokens: `['X', 'or', 'û', ' j', 'ñ', 'ii', ' Nu', ' k', "'o", ' ri', ' s', 'igo', 'ji', ' yo', ' j', 'ñ', 'atr', 'jo', ' Tex', 'e', ' in', ' dy', 'oj', 'ui', ' ri', ' �', '�', 'at', 'jo', 'ji', ' j', 'ñ', 'at', 'jo', ',', ' ri', ' b', "'", 'û', 'b'] ...`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

**GPT-4o / GPT-5.x (o200k_base)** — 51 tokens, round-trip ✅
- ids: `[55, 267, 8596, 441, 1871, 3573, 18880, 372, 43458, 10274, 181303, 4133, 7243, 441, 1871, 11688, 4379, 10614, 68, 306, 272, 4925, 73, 1866, 10274, 47973, 266, 4379, 4133, 441, 1871, 266, 4379, 11, 10274, 287, 6, 8596, 65, 6] ...`
- tokens: `['X', 'or', 'û', ' j', 'ñ', 'ii', ' Nu', ' k', "'o", ' ri', ' sigo', 'ji', ' yo', ' j', 'ñ', 'atr', 'jo', ' Tex', 'e', ' in', ' d', 'yo', 'j', 'ui', ' ri', ' ñ', 'at', 'jo', 'ji', ' j', 'ñ', 'at', 'jo', ',', ' ri', ' b', "'", 'û', 'b', "'"] ...`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

**Gemma 4** — 52 tokens, round-trip ✅
- ids: `[236917, 504, 238125, 673, 237168, 3436, 18446, 620, 236789, 236748, 3382, 10351, 14289, 12385, 673, 237168, 72514, 5400, 8193, 236744, 528, 16578, 4315, 2450, 3382, 131079, 502, 236804, 14289, 673, 237168, 502, 5400, 236764, 3382, 518, 236789, 238125, 236763, 236789] ...`
- tokens: `['X', 'or', 'û', '▁j', 'ñ', 'ii', '▁Nu', '▁k', "'", 'o', '▁ri', '▁sig', 'oji', '▁yo', '▁j', 'ñ', 'atr', 'jo', '▁Tex', 'e', '▁in', '▁dy', 'oj', 'ui', '▁ri', '▁ñ', 'at', 'j', 'oji', '▁j', 'ñ', 'at', 'jo', ',', '▁ri', '▁b', "'", 'û', 'b', "'"] ...`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

**Meta Muse Glimmer** — 51 tokens, round-trip ✅
- ids: `[68, 267, 10963, 493, 2261, 2778, 22688, 383, 59512, 12317, 5940, 50565, 18686, 493, 2261, 19591, 4540, 13663, 81, 310, 14764, 5114, 1544, 12317, 131440, 265, 4540, 3600, 493, 2261, 265, 4540, 24, 12317, 297, 19, 10963, 78, 19, 10963] ...`
- tokens: `['X', 'or', 'Ã»', 'Ġj', 'Ã±', 'ii', 'ĠNu', 'Ġk', "'o", 'Ġri', 'Ġsig', 'oji', 'Ġyo', 'Ġj', 'Ã±', 'atr', 'jo', 'ĠTex', 'e', 'Ġin', 'Ġdy', 'oj', 'ui', 'Ġri', 'ĠÃ±', 'at', 'jo', 'ji', 'Ġj', 'Ã±', 'at', 'jo', ',', 'Ġri', 'Ġb', "'", 'Ã»', 'b', "'", 'Ã»'] ...`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

**Mistral Large 3** — 47 tokens, round-trip ❌
- ids: `[1088, 1270, 1251, 1106, 1241, 4743, 1078, 2699, 22084, 1275, 1351, 3659, 5077, 3659, 1241, 47957, 4375, 37588, 1101, 72893, 109156, 11667, 1241, 1269, 1106, 3659, 2043, 1241, 1269, 4375, 1044, 8376, 1039, 1251, 1098, 1039, 1251, 1106, 1552, 1039] ...`
- tokens: `['X', 'or', 'û', 'j', 'ñ', 'ii', 'N', 'uk', "'or", 'is', 'ig', 'oj', 'iy', 'oj', 'ñ', 'atr', 'jo', 'Tex', 'e', 'indy', 'oju', 'iri', 'ñ', 'at', 'j', 'oj', 'ij', 'ñ', 'at', 'jo', ',', 'rib', "'", 'û', 'b', "'", 'û', 'j', 'ik', "'"] ...`
- decoded: `XorûjñiiNuk'orisigojiyojñatrjoTexeindyojuiriñatjojijñatjo,rib'ûb'ûjik'axoñijomû,ri`

**Qwen3.8** — 53 tokens, round-trip ✅
- ids: `[55, 269, 28799, 492, 5476, 3680, 31257, 580, 90253, 23426, 274, 7588, 7508, 28534, 492, 5476, 58925, 7078, 30434, 68, 303, 13554, 20612, 1896, 23426, 1624, 109, 266, 7078, 7508, 492, 5476, 266, 7078, 11, 23426, 292, 6, 28799, 65] ...`
- tokens: `['X', 'or', 'Ã»', 'Ġj', 'Ã±', 'ii', 'ĠNu', 'Ġk', "'o", 'Ġri', 'Ġs', 'igo', 'ji', 'Ġyo', 'Ġj', 'Ã±', 'atr', 'jo', 'ĠTex', 'e', 'Ġin', 'Ġdy', 'oj', 'ui', 'Ġri', 'ĠÃ', '±', 'at', 'jo', 'ji', 'Ġj', 'Ã±', 'at', 'jo', ',', 'Ġri', 'Ġb', "'", 'Ã»', 'b'] ...`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

**DeepSeek-V4-Flash** — 53 tokens, round-trip ✅
- ids: `[58, 272, 19258, 597, 5119, 4268, 42104, 473, 97076, 9527, 15527, 82644, 48748, 597, 5119, 268, 84, 7079, 10487, 71, 295, 25946, 9688, 5016, 9527, 110007, 268, 7079, 7063, 597, 5119, 268, 7079, 14, 9527, 291, 9, 19258, 68, 9] ...`
- tokens: `['X', 'or', 'Ã»', 'Ġj', 'Ã±', 'ii', 'ĠNu', 'Ġk', "'o", 'Ġri', 'Ġsig', 'oji', 'Ġyo', 'Ġj', 'Ã±', 'at', 'r', 'jo', 'ĠTex', 'e', 'Ġin', 'Ġdy', 'oj', 'ui', 'Ġri', 'ĠÃ±', 'at', 'jo', 'ji', 'Ġj', 'Ã±', 'at', 'jo', ',', 'Ġri', 'Ġb', "'", 'Ã»', 'b', "'"] ...`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

**GLM-5.2** — 53 tokens, round-trip ✅
- ids: `[55, 269, 29657, 502, 5653, 3808, 32179, 595, 92689, 24116, 274, 7836, 7754, 29385, 502, 5653, 60550, 7305, 31337, 68, 304, 13946, 21217, 1963, 24116, 1683, 109, 266, 7305, 7754, 502, 5653, 266, 7305, 11, 24116, 293, 6, 29657, 65] ...`
- tokens: `['X', 'or', 'Ã»', 'Ġj', 'Ã±', 'ii', 'ĠNu', 'Ġk', "'o", 'Ġri', 'Ġs', 'igo', 'ji', 'Ġyo', 'Ġj', 'Ã±', 'atr', 'jo', 'ĠTex', 'e', 'Ġin', 'Ġdy', 'oj', 'ui', 'Ġri', 'ĠÃ', '±', 'at', 'jo', 'ji', 'Ġj', 'Ã±', 'at', 'jo', ',', 'Ġri', 'Ġb', "'", 'Ã»', 'b'] ...`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

**Kimi K2.6** — 52 tokens, round-trip ✅
- ids: `[142334, 37401, 712, 13740, 6538, 57411, 718, 117724, 14401, 15265, 17680, 35064, 712, 13740, 53599, 18405, 12329, 68, 306, 24860, 6386, 3281, 14401, 3648, 109, 266, 73, 17680, 712, 13740, 266, 18405, 11, 14401, 291, 6, 37401, 65, 6, 37401] ...`
- tokens: `['Xor', 'Ã»', 'Ġj', 'Ã±', 'ii', 'ĠNu', 'Ġk', "'o", 'Ġri', 'Ġsig', 'oji', 'Ġyo', 'Ġj', 'Ã±', 'atr', 'jo', 'ĠTex', 'e', 'Ġin', 'Ġdy', 'oj', 'ui', 'Ġri', 'ĠÃ', '±', 'at', 'j', 'oji', 'Ġj', 'Ã±', 'at', 'jo', ',', 'Ġri', 'Ġb', "'", 'Ã»', 'b', "'", 'Ã»'] ...`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

**NLLB-200** — 51 tokens, round-trip ❌
- ids: `[1158, 37, 249006, 61, 248428, 3386, 3615, 8, 248116, 248064, 570, 1525, 79818, 533, 61, 248428, 22191, 638, 2048, 3421, 108, 141436, 33753, 570, 2407, 20, 638, 320, 61, 108986, 638, 248079, 570, 16, 248116, 249006, 248076, 248116, 249006, 320] ...`
- tokens: `['▁X', 'or', 'û', '▁j', 'ñ', 'ii', '▁Nu', '▁k', "'", 'o', '▁ri', '▁sig', 'oji', '▁yo', '▁j', 'ñ', 'atr', 'jo', '▁Te', 'xe', '▁in', '▁dyo', 'jui', '▁ri', '▁ñ', 'at', 'jo', 'ji', '▁j', 'ñat', 'jo', ',', '▁ri', '▁b', "'", 'û', 'b', "'", 'û', 'ji'] ...`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

**ByT5 (pure byte-level)** — 112 tokens, round-trip ✅
- ids: `[91, 114, 117, 198, 190, 35, 109, 198, 180, 108, 108, 35, 81, 120, 35, 110, 42, 114, 35, 117, 108, 35, 118, 108, 106, 114, 109, 108, 35, 124, 114, 35, 109, 198, 180, 100, 119, 117, 109, 114] ...`
- tokens: `['X', 'o', 'r', 'Ã', '»', ' ', 'j', 'Ã', '±', 'i', 'i', ' ', 'N', 'u', ' ', 'k', "'", 'o', ' ', 'r', 'i', ' ', 's', 'i', 'g', 'o', 'j', 'i', ' ', 'y', 'o', ' ', 'j', 'Ã', '±', 'a', 't', 'r', 'j', 'o'] ...`
- decoded: `Xorû jñii Nu k'o ri sigoji yo jñatrjo Texe in dyojui ri ñatjoji jñatjo, ri b'ûb'ûji k'a xoñijomû, ri…`

---
### vmp — En naxijen

**Source text (first 100 chars):**
> Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…

**Tachiwin (ours)** — 30 tokens, round-trip ✅
- ids: `[50197, 2989, 57663, 558, 9619, 889, 5736, 1340, 16692, 884, 3588, 35426, 7693, 4607, 24225, 1692, 658, 17610, 1434, 1692, 5675, 1434, 571, 952, 20123, 1888, 16746, 39652, 30311, 1506]`
- tokens: `['Nda', 'ÃŃĠk', 'ÃºĠts', 'en', 'ijm', 'iĠk', 'ÃºĠk', 'ji', 'aĠtit', 'Ã³n', 'jon', '.ĠChu', 'tâĢĻ', 'ayaj', 'unĠch', 'itu', 'chi', '.ĠNg', 'uĠch', 'itu', ',Ġng', 'uĠch', 'it', 'uĠt', 'jian', 'aĠng', 'aniâĢĻ', 'ya,Ġn', 'guĠn', 'âĢ¦']`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…`

**GPT-2** — 52 tokens, round-trip ✅
- ids: `[45, 6814, 8836, 479, 21356, 256, 6248, 2926, 11632, 479, 21356, 479, 73, 544, 5259, 18840, 46286, 13, 609, 315, 447, 247, 323, 1228, 403, 442, 270, 22200, 13, 399, 5162, 442, 34272, 11, 299, 5162, 442, 34272, 256, 73] ...`
- tokens: `['N', 'da', 'ÃŃ', 'Ġk', 'Ãº', 'Ġt', 'sen', 'ij', 'mi', 'Ġk', 'Ãº', 'Ġk', 'j', 'ia', 'Ġtit', 'Ã³n', 'jon', '.', 'ĠCh', 'ut', 'âĢ', 'Ļ', 'ay', 'aj', 'un', 'Ġch', 'it', 'uchi', '.', 'ĠN', 'gu', 'Ġch', 'itu', ',', 'Ġn', 'gu', 'Ġch', 'itu', 'Ġt', 'j'] ...`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 47 tokens, round-trip ✅
- ids: `[45, 3315, 2483, 597, 6792, 10814, 268, 3251, 8318, 597, 6792, 43141, 689, 8305, 3244, 35265, 13, 921, 332, 529, 352, 1662, 359, 523, 275, 56017, 13, 452, 8890, 523, 33462, 11, 7933, 84, 523, 33462, 66354, 12699, 7933, 5676] ...`
- tokens: `['N', 'da', 'í', ' k', 'ú', ' ts', 'en', 'ij', 'mi', ' k', 'ú', ' kj', 'ia', ' tit', 'ón', 'jon', '.', ' Ch', 'ut', '’', 'ay', 'aj', 'un', ' ch', 'it', 'uchi', '.', ' N', 'gu', ' ch', 'itu', ',', ' ng', 'u', ' ch', 'itu', ' tj', 'iana', ' ng', 'ani'] ...`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…`

**GPT-4o / GPT-5.x (o200k_base)** — 40 tokens, round-trip ✅
- ids: `[45, 2529, 556, 172275, 6601, 262, 681, 3900, 172275, 22577, 535, 7831, 5253, 11016, 13, 1036, 339, 198724, 1255, 373, 136681, 80546, 13, 478, 5130, 549, 7642, 11, 63380, 549, 7642, 39794, 8647, 1657, 3048, 166813, 11, 63380, 297, 1131]`
- tokens: `['N', 'da', 'í', ' kú', ' ts', 'en', 'ij', 'mi', ' kú', ' kj', 'ia', ' tit', 'ón', 'jon', '.', ' Ch', 'ut', '’ay', 'aj', 'un', ' chit', 'uchi', '.', ' N', 'gu', ' ch', 'itu', ',', ' ngu', ' ch', 'itu', ' tj', 'iana', ' ng', 'ani', '’ya', ',', ' ngu', ' n', '…']`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…`

**Gemma 4** — 42 tokens, round-trip ✅
- ids: `[236797, 1926, 236928, 194216, 494, 7561, 1636, 1327, 194216, 83969, 722, 6456, 1284, 16582, 236761, 971, 550, 236858, 571, 1196, 602, 169044, 33734, 236761, 646, 5025, 677, 12829, 236764, 52953, 677, 12829, 60034, 9464, 111821, 236747, 236858, 2373, 236764, 52953] ...`
- tokens: `['N', 'da', 'í', '▁kú', '▁t', 'sen', 'ij', 'mi', '▁kú', '▁kj', 'ia', '▁tit', 'ón', 'jon', '.', '▁Ch', 'ut', '’', 'ay', 'aj', 'un', '▁chit', 'uchi', '.', '▁N', 'gu', '▁ch', 'itu', ',', '▁ngu', '▁ch', 'itu', '▁tj', 'iana', '▁ngan', 'i', '’', 'ya', ',', '▁ngu'] ...`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…`

**Meta Muse Glimmer** — 42 tokens, round-trip ✅
- ids: `[58, 2382, 561, 180964, 260, 8058, 1170, 3652, 180964, 81763, 501, 8331, 4786, 11279, 26, 961, 318, 524, 409, 993, 309, 522, 283, 55623, 26, 448, 5779, 522, 3086, 24, 26418, 522, 3086, 38128, 9453, 1306, 4086, 106370, 24, 26418] ...`
- tokens: `['N', 'da', 'ÃŃ', 'ĠkÃº', 'Ġt', 'sen', 'ij', 'mi', 'ĠkÃº', 'Ġkj', 'ia', 'Ġtit', 'Ã³n', 'jon', '.', 'ĠCh', 'ut', 'âĢĻ', 'ay', 'aj', 'un', 'Ġch', 'it', 'uchi', '.', 'ĠN', 'gu', 'Ġch', 'itu', ',', 'Ġngu', 'Ġch', 'itu', 'Ġtj', 'iana', 'Ġng', 'ani', 'âĢĻya', ',', 'Ġngu'] ...`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…`

**Mistral Large 3** — 41 tokens, round-trip ❌
- ids: `[1078, 3190, 1237, 1107, 1250, 2392, 1262, 2043, 1109, 1552, 1250, 1107, 5297, 1269, 1276, 1243, 1110, 10705, 1046, 2814, 1341, 1417, 2146, 8919, 1276, 47514, 8787, 1103, 2399, 3111, 1044, 1716, 2399, 1276, 1341, 83439, 1533, 103187, 1044, 1716] ...`
- tokens: `['N', 'da', 'í', 'k', 'ú', 'ts', 'en', 'ij', 'm', 'ik', 'ú', 'k', 'ji', 'at', 'it', 'ó', 'n', 'jon', '.', 'Ch', 'ut', 'ay', 'aj', 'unch', 'it', 'uchi', '.N', 'g', 'uch', 'itu', ',', 'ng', 'uch', 'it', 'ut', 'jian', 'ang', 'aniya', ',', 'ng'] ...`
- decoded: `Ndaíkútsenijmikúkjiatitónjon.Chutayajunchituchi.Nguchitu,nguchitutjiananganiya,ngun`

**Qwen3.8** — 45 tokens, round-trip ✅
- ids: `[45, 3131, 2347, 580, 6445, 10277, 268, 3071, 7898, 580, 6445, 40651, 667, 7885, 3064, 33035, 13, 882, 330, 515, 347, 1573, 354, 509, 275, 53071, 13, 443, 8452, 509, 31294, 11, 155123, 509, 31294, 63051, 12061, 7531, 5385, 515] ...`
- tokens: `['N', 'da', 'ÃŃ', 'Ġk', 'Ãº', 'Ġts', 'en', 'ij', 'mi', 'Ġk', 'Ãº', 'Ġkj', 'ia', 'Ġtit', 'Ã³n', 'jon', '.', 'ĠCh', 'ut', 'âĢĻ', 'ay', 'aj', 'un', 'Ġch', 'it', 'uchi', '.', 'ĠN', 'gu', 'Ġch', 'itu', ',', 'Ġngu', 'Ġch', 'itu', 'Ġtj', 'iana', 'Ġng', 'ani', 'âĢĻ'] ...`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…`

**DeepSeek-V4-Flash** — 47 tokens, round-trip ✅
- ids: `[48, 4623, 1033, 473, 4180, 259, 9750, 2047, 7216, 473, 4180, 77495, 601, 10074, 2320, 21125, 16, 899, 333, 442, 386, 1587, 371, 537, 279, 37646, 16, 471, 8320, 537, 2750, 14, 313, 8320, 537, 2750, 88058, 10359, 90530, 75] ...`
- tokens: `['N', 'da', 'ÃŃ', 'Ġk', 'Ãº', 'Ġt', 'sen', 'ij', 'mi', 'Ġk', 'Ãº', 'Ġkj', 'ia', 'Ġtit', 'Ã³n', 'jon', '.', 'ĠCh', 'ut', 'âĢĻ', 'ay', 'aj', 'un', 'Ġch', 'it', 'uchi', '.', 'ĠN', 'gu', 'Ġch', 'itu', ',', 'Ġn', 'gu', 'Ġch', 'itu', 'Ġtj', 'iana', 'Ġngan', 'i'] ...`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…`

**GLM-5.2** — 45 tokens, round-trip ✅
- ids: `[45, 3235, 2426, 595, 6654, 10586, 268, 3172, 8154, 595, 6654, 41804, 685, 8141, 3165, 34000, 13, 910, 332, 527, 352, 1630, 359, 521, 275, 54549, 13, 451, 8716, 521, 32217, 11, 135259, 521, 32217, 64778, 12411, 7777, 5559, 527] ...`
- tokens: `['N', 'da', 'ÃŃ', 'Ġk', 'Ãº', 'Ġts', 'en', 'ij', 'mi', 'Ġk', 'Ãº', 'Ġkj', 'ia', 'Ġtit', 'Ã³n', 'jon', '.', 'ĠCh', 'ut', 'âĢĻ', 'ay', 'aj', 'un', 'Ġch', 'it', 'uchi', '.', 'ĠN', 'gu', 'Ġch', 'itu', ',', 'Ġngu', 'Ġch', 'itu', 'Ġtj', 'iana', 'Ġng', 'ani', 'âĢĻ'] ...`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…`

**Kimi K2.6** — 48 tokens, round-trip ✅
- ids: `[45, 5217, 3831, 718, 9654, 15883, 271, 3694, 8689, 718, 9654, 718, 110350, 15205, 20693, 51734, 13, 1368, 358, 553, 385, 2835, 445, 650, 277, 102154, 13, 575, 13866, 650, 22845, 11, 326, 13866, 650, 22845, 258, 73, 17062, 66099] ...`
- tokens: `['N', 'da', 'ÃŃ', 'Ġk', 'Ãº', 'Ġts', 'en', 'ij', 'mi', 'Ġk', 'Ãº', 'Ġk', 'jia', 'Ġtit', 'Ã³n', 'jon', '.', 'ĠCh', 'ut', 'âĢĻ', 'ay', 'aj', 'un', 'Ġch', 'it', 'uchi', '.', 'ĠN', 'gu', 'Ġch', 'itu', ',', 'Ġn', 'gu', 'Ġch', 'itu', 'Ġt', 'j', 'iana', 'Ġngan'] ...`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…`

**NLLB-200** — 40 tokens, round-trip ❌
- ids: `[8051, 248159, 19619, 863, 430, 248086, 517, 19619, 11104, 97, 4611, 611, 2646, 248075, 852, 105, 3, 506, 17214, 228, 734, 981, 248075, 29951, 228, 734, 248079, 3407, 228, 734, 7, 320, 125, 92823, 3, 115, 248079, 3407, 5, 284]`
- tokens: `['▁Nda', 'í', '▁kú', '▁ts', 'eni', 'j', 'mi', '▁kú', '▁kj', 'ia', '▁tit', 'ón', 'jon', '.', '▁Ch', 'ut', '<unk>', 'aya', 'jun', '▁ch', 'itu', 'chi', '.', '▁Ngu', '▁ch', 'itu', ',', '▁ngu', '▁ch', 'itu', '▁t', 'ji', 'ana', '▁ngani', '<unk>', 'ya', ',', '▁ngu', '▁n', '...']`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut<unk>ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani<unk>y…`

**ByT5 (pure byte-level)** — 111 tokens, round-trip ✅
- ids: `[81, 103, 100, 198, 176, 35, 110, 198, 189, 35, 119, 118, 104, 113, 108, 109, 112, 108, 35, 110, 198, 189, 35, 110, 109, 108, 100, 35, 119, 108, 119, 198, 182, 113, 109, 114, 113, 49, 35, 70] ...`
- tokens: `['N', 'd', 'a', 'Ã', '\xad', ' ', 'k', 'Ã', 'º', ' ', 't', 's', 'e', 'n', 'i', 'j', 'm', 'i', ' ', 'k', 'Ã', 'º', ' ', 'k', 'j', 'i', 'a', ' ', 't', 'i', 't', 'Ã', '³', 'n', 'j', 'o', 'n', '.', ' ', 'C'] ...`
- decoded: `Ndaí kú tsenijmi kú kjia titónjon. Chut’ayajun chituchi. Ngu chitu, ngu chitu tjiana ngani’ya, ngu n…`

---
### mzi — En ningotsie

**Source text (first 100 chars):**
> kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…

**Tachiwin (ours)** — 32 tokens, round-trip ✅
- ids: `[4912, 616, 5008, 985, 12561, 823, 820, 2712, 11575, 616, 1017, 21166, 19226, 28004, 62746, 4338, 369, 4065, 782, 951, 38418, 58606, 1042, 14268, 1183, 6143, 1179, 674, 979, 611, 14785, 1506]`
- tokens: `['kju', 'ak', 'itiĠ', 'Ch', 'jenĠ', 'ng', 'aĠx', 'cha', 'aĠkju', 'ak', 'iti', 'i,Ġm', 'iĠkju', 'akit', 'iĠxiĠb', 'uti', 'x', 'aman', 'aĠk', 'oĠm', 'ÃŃĠkju', 'akix', 'iĠx', 'iĠtj', 'ÃŃĠn', 'axi', 'âĢĳn', 'ax', 'ind', 'aĠn', 'ÃŃm', 'âĢ¦']`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…`

**GPT-2** — 52 tokens, round-trip ✅
- ids: `[74, 14396, 461, 8846, 609, 48796, 299, 4908, 2124, 354, 7252, 479, 14396, 461, 270, 4178, 11, 21504, 479, 14396, 461, 8846, 2124, 72, 475, 844, 321, 2271, 41727, 285, 8836, 479, 14396, 461, 844, 72, 2124, 72, 256, 73] ...`
- tokens: `['k', 'ju', 'ak', 'iti', 'ĠCh', 'jen', 'Ġn', 'ga', 'Ġx', 'ch', 'aa', 'Ġk', 'ju', 'ak', 'it', 'ii', ',', 'Ġmi', 'Ġk', 'ju', 'ak', 'iti', 'Ġx', 'i', 'Ġbut', 'ix', 'am', 'ana', 'Ġko', 'Ġm', 'ÃŃ', 'Ġk', 'ju', 'ak', 'ix', 'i', 'Ġx', 'i', 'Ġt', 'j'] ...`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 45 tokens, round-trip ✅
- ids: `[74, 8783, 587, 12583, 921, 24041, 94246, 865, 331, 5418, 597, 8783, 98501, 3893, 11, 9686, 597, 8783, 587, 12583, 38690, 719, 953, 309, 3444, 15593, 77426, 597, 8783, 587, 953, 72, 38690, 66354, 2483, 308, 710, 72, 57064, 77] ...`
- tokens: `['k', 'ju', 'ak', 'iti', ' Ch', 'jen', ' nga', ' x', 'ch', 'aa', ' k', 'ju', 'akit', 'ii', ',', ' mi', ' k', 'ju', 'ak', 'iti', ' xi', ' but', 'ix', 'am', 'ana', ' ko', ' mí', ' k', 'ju', 'ak', 'ix', 'i', ' xi', ' tj', 'í', ' n', 'ax', 'i', '‑', 'n'] ...`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…`

**GPT-4o / GPT-5.x (o200k_base)** — 42 tokens, round-trip ✅
- ids: `[74, 4734, 422, 3889, 1036, 8090, 5111, 1215, 332, 3545, 372, 4734, 41609, 3573, 11, 3997, 372, 4734, 422, 3889, 26869, 889, 1128, 130205, 3194, 30310, 372, 4734, 422, 73360, 26869, 39794, 556, 898, 22180, 50005, 77, 1362, 7878, 297] ...`
- tokens: `['k', 'ju', 'ak', 'iti', ' Ch', 'jen', ' nga', ' x', 'ch', 'aa', ' k', 'ju', 'akit', 'ii', ',', ' mi', ' k', 'ju', 'ak', 'iti', ' xi', ' but', 'ix', 'amana', ' ko', ' mí', ' k', 'ju', 'ak', 'ixi', ' xi', ' tj', 'í', ' na', 'xi', '‑', 'n', 'ax', 'inda', ' n'] ...`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…`

**Gemma 4** — 42 tokens, round-trip ✅
- ids: `[236767, 6686, 628, 4037, 971, 11608, 14072, 1123, 4936, 236746, 620, 6686, 58672, 3436, 236764, 3628, 620, 6686, 628, 4037, 40702, 840, 1205, 153875, 6431, 35748, 620, 6686, 628, 188257, 40702, 60034, 236928, 538, 103211, 240556, 236749, 1124, 11522, 538] ...`
- tokens: `['k', 'ju', 'ak', 'iti', '▁Ch', 'jen', '▁nga', '▁x', 'cha', 'a', '▁k', 'ju', 'akit', 'ii', ',', '▁mi', '▁k', 'ju', 'ak', 'iti', '▁xi', '▁but', 'ix', 'amana', '▁ko', '▁mí', '▁k', 'ju', 'ak', 'ixi', '▁xi', '▁tj', 'í', '▁n', 'axi', '‑', 'n', 'ax', 'inda', '▁n'] ...`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…`

**Meta Muse Glimmer** — 42 tokens, round-trip ✅
- ids: `[87, 6658, 447, 4674, 961, 8683, 11849, 831, 3420, 77, 383, 6658, 34574, 2778, 24, 4049, 383, 6658, 447, 4674, 39010, 1108, 1057, 316, 2089, 6205, 42926, 383, 6658, 447, 169259, 39010, 38128, 561, 307, 26018, 25850, 90, 842, 11274] ...`
- tokens: `['k', 'ju', 'ak', 'iti', 'ĠCh', 'jen', 'Ġnga', 'Ġx', 'cha', 'a', 'Ġk', 'ju', 'akit', 'ii', ',', 'Ġmi', 'Ġk', 'ju', 'ak', 'iti', 'Ġxi', 'Ġbut', 'ix', 'am', 'ana', 'Ġko', 'ĠmÃŃ', 'Ġk', 'ju', 'ak', 'ixi', 'Ġxi', 'Ġtj', 'ÃŃ', 'Ġn', 'axi', 'âĢĳ', 'n', 'ax', 'inda'] ...`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…`

**Mistral Large 3** — 41 tokens, round-trip ❌
- ids: `[1107, 5517, 1489, 6770, 2814, 7930, 1716, 2753, 4202, 1489, 5517, 115606, 4743, 38666, 1552, 5517, 115606, 2111, 1612, 1341, 2111, 10833, 1489, 1313, 1237, 1107, 5517, 1489, 2111, 2111, 1276, 1106, 1237, 2302, 1120, 2208, 1120, 1629, 1271, 1237] ...`
- tokens: `['k', 'ju', 'ak', 'iti', 'Ch', 'jen', 'ng', 'ax', 'cha', 'ak', 'ju', 'akit', 'ii', ',m', 'ik', 'ju', 'akit', 'ix', 'ib', 'ut', 'ix', 'aman', 'ak', 'om', 'í', 'k', 'ju', 'ak', 'ix', 'ix', 'it', 'j', 'í', 'na', 'x', 'ina', 'x', 'ind', 'an', 'í'] ...`
- decoded: `kjuakitiChjenngaxchaakjuakitii,mikjuakitixibutixamanakomíkjuakixixitjínaxinaxindaním`

**Qwen3.8** — 44 tokens, round-trip ✅
- ids: `[74, 8350, 570, 11950, 882, 22443, 89940, 830, 329, 5137, 580, 8350, 94041, 3680, 11, 9217, 580, 8350, 570, 11950, 36346, 694, 911, 242203, 14792, 73715, 580, 8350, 570, 911, 72, 36346, 63051, 2347, 307, 686, 72, 54087, 77, 686] ...`
- tokens: `['k', 'ju', 'ak', 'iti', 'ĠCh', 'jen', 'Ġnga', 'Ġx', 'ch', 'aa', 'Ġk', 'ju', 'akit', 'ii', ',', 'Ġmi', 'Ġk', 'ju', 'ak', 'iti', 'Ġxi', 'Ġbut', 'ix', 'amana', 'Ġko', 'ĠmÃŃ', 'Ġk', 'ju', 'ak', 'ix', 'i', 'Ġxi', 'Ġtj', 'ÃŃ', 'Ġn', 'ax', 'i', 'âĢĳ', 'n', 'ax'] ...`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[77, 13326, 480, 11748, 899, 20032, 6503, 1527, 348, 7478, 473, 13326, 29889, 4268, 14, 4924, 473, 13326, 480, 11748, 44357, 790, 1423, 356, 3393, 17465, 65832, 473, 13326, 480, 1423, 75, 44357, 259, 71110, 313, 79248, 43360, 80, 1325] ...`
- tokens: `['k', 'ju', 'ak', 'iti', 'ĠCh', 'jen', 'Ġnga', 'Ġx', 'ch', 'aa', 'Ġk', 'ju', 'akit', 'ii', ',', 'Ġmi', 'Ġk', 'ju', 'ak', 'iti', 'Ġxi', 'Ġbut', 'ix', 'am', 'ana', 'Ġko', 'ĠmÃŃ', 'Ġk', 'ju', 'ak', 'ix', 'i', 'Ġxi', 'Ġt', 'jÃŃ', 'Ġn', 'axi', 'âĢĳ', 'n', 'ax'] ...`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…`

**GLM-5.2** — 45 tokens, round-trip ✅
- ids: `[74, 8612, 585, 12297, 910, 23103, 92365, 856, 331, 5305, 595, 8612, 96582, 3808, 11, 9493, 595, 8612, 585, 12297, 37395, 714, 941, 309, 3362, 15224, 75718, 595, 8612, 585, 941, 72, 37395, 64778, 2426, 308, 706, 72, 55588, 77] ...`
- tokens: `['k', 'ju', 'ak', 'iti', 'ĠCh', 'jen', 'Ġnga', 'Ġx', 'ch', 'aa', 'Ġk', 'ju', 'akit', 'ii', ',', 'Ġmi', 'Ġk', 'ju', 'ak', 'iti', 'Ġxi', 'Ġbut', 'ix', 'am', 'ana', 'Ġko', 'ĠmÃŃ', 'Ġk', 'ju', 'ak', 'ix', 'i', 'Ġxi', 'Ġtj', 'ÃŃ', 'Ġn', 'ax', 'i', 'âĢĳ', 'n'] ...`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…`

**Kimi K2.6** — 45 tokens, round-trip ✅
- ids: `[74, 20009, 732, 23465, 1368, 25850, 8901, 1288, 409, 7028, 718, 20009, 150032, 6538, 11, 21333, 718, 20009, 732, 23465, 51021, 996, 1274, 336, 5060, 26885, 300, 3831, 718, 20009, 732, 117147, 51021, 258, 73, 3831, 326, 20121, 95609, 77] ...`
- tokens: `['k', 'ju', 'ak', 'iti', 'ĠCh', 'jen', 'Ġnga', 'Ġx', 'ch', 'aa', 'Ġk', 'ju', 'akit', 'ii', ',', 'Ġmi', 'Ġk', 'ju', 'ak', 'iti', 'Ġxi', 'Ġbut', 'ix', 'am', 'ana', 'Ġko', 'Ġm', 'ÃŃ', 'Ġk', 'ju', 'ak', 'ixi', 'Ġxi', 'Ġt', 'j', 'ÃŃ', 'Ġn', 'axi', 'âĢĳ', 'n'] ...`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…`

**NLLB-200** — 38 tokens, round-trip ❌
- ids: `[8, 488, 213803, 852, 1542, 295, 397, 25761, 8, 488, 31, 72192, 248079, 317, 8, 488, 213803, 3512, 548, 24498, 35125, 262, 3939, 8, 488, 667, 1678, 3512, 7, 9055, 62, 1678, 250661, 169, 248153, 2530, 65060, 284]`
- tokens: `['▁k', 'ju', 'akiti', '▁Ch', 'jen', '▁nga', '▁x', 'chaa', '▁k', 'ju', 'ak', 'itii', ',', '▁mi', '▁k', 'ju', 'akiti', '▁xi', '▁bu', 'tix', 'amana', '▁ko', '▁mí', '▁k', 'ju', 'aki', 'xi', '▁xi', '▁t', 'jí', '▁na', 'xi', '‐', 'na', 'x', 'inda', '▁ním', '...']`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‐naxinda ním…`

**ByT5 (pure byte-level)** — 108 tokens, round-trip ✅
- ids: `[110, 109, 120, 100, 110, 108, 119, 108, 35, 70, 107, 109, 104, 113, 35, 113, 106, 100, 35, 123, 102, 107, 100, 100, 35, 110, 109, 120, 100, 110, 108, 119, 108, 108, 47, 35, 112, 108, 35, 110] ...`
- tokens: `['k', 'j', 'u', 'a', 'k', 'i', 't', 'i', ' ', 'C', 'h', 'j', 'e', 'n', ' ', 'n', 'g', 'a', ' ', 'x', 'c', 'h', 'a', 'a', ' ', 'k', 'j', 'u', 'a', 'k', 'i', 't', 'i', 'i', ',', ' ', 'm', 'i', ' ', 'k'] ...`
- decoded: `kjuakiti Chjen nga xchaa kjuakitii, mi kjuakiti xi butixamana ko mí kjuakixi xi tjí naxi‑naxinda ním…`

---
### maj — Kinꞌekꞌatiya, Ntaxjo̱

**Source text (first 100 chars):**
> Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…

**Tachiwin (ours)** — 30 tokens, round-trip ✅
- ids: `[337, 917, 1203, 4572, 9147, 795, 36314, 700, 1209, 1042, 1150, 9838, 14158, 369, 782, 1551, 7066, 892, 61744, 3588, 4627, 48195, 1042, 16762, 1523, 1523, 8998, 3857, 1012, 1506]`
- tokens: `['X', 'uj', 'uĠx', 'iĠti', 'bak', 'uĠn', 'iĠxiĠts', 'iĠn', 'ank', 'iĠx', 'iĠch', 'ÃłĠ', 'Ã¨nĠn', 'x', 'aĠk', 'oĠx', 'utaĠx', 'iĠj', 'mÃłĠn', 'jon', 'ite', 'aĠmiĠn', 'iĠx', 'iĠne', 'aĠku', 'aĠku', 'iĠchi', 'inĠx', 'iĠm', 'âĢ¦']`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

**GPT-2** — 53 tokens, round-trip ✅
- ids: `[55, 84, 14396, 2124, 72, 256, 571, 8719, 37628, 2124, 72, 256, 13396, 299, 962, 72, 2124, 72, 442, 24247, 6184, 101, 77, 299, 27865, 41727, 2124, 29822, 2124, 72, 474, 76, 24247, 299, 73, 46285, 64, 21504, 37628, 2124] ...`
- tokens: `['X', 'u', 'ju', 'Ġx', 'i', 'Ġt', 'ib', 'aku', 'Ġni', 'Ġx', 'i', 'Ġt', 'si', 'Ġn', 'ank', 'i', 'Ġx', 'i', 'Ġch', 'Ãł', 'ĠÃ', '¨', 'n', 'Ġn', 'xa', 'Ġko', 'Ġx', 'uta', 'Ġx', 'i', 'Ġj', 'm', 'Ãł', 'Ġn', 'j', 'onite', 'a', 'Ġmi', 'Ġni', 'Ġx'] ...`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 44 tokens, round-trip ✅
- ids: `[55, 73401, 38690, 259, 581, 24468, 13080, 38690, 259, 6455, 308, 1201, 72, 38690, 523, 6496, 11676, 77, 308, 9786, 15593, 865, 16382, 38690, 96767, 6496, 308, 35265, 635, 64, 9686, 13080, 38690, 841, 64, 597, 4381, 597, 2005, 26883] ...`
- tokens: `['X', 'uju', ' xi', ' t', 'ib', 'aku', ' ni', ' xi', ' t', 'si', ' n', 'ank', 'i', ' xi', ' ch', 'à', ' è', 'n', ' n', 'xa', ' ko', ' x', 'uta', ' xi', ' jm', 'à', ' n', 'jon', 'ite', 'a', ' mi', ' ni', ' xi', ' ne', 'a', ' k', 'ua', ' k', 'ui', ' chi'] ...`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

**GPT-4o / GPT-5.x (o200k_base)** — 36 tokens, round-trip ✅
- ids: `[55, 51380, 26869, 57489, 9385, 2565, 26869, 147067, 297, 75435, 26869, 549, 708, 93153, 297, 16074, 3194, 1215, 7010, 26869, 178927, 708, 8979, 133335, 64, 3997, 2565, 26869, 183531, 56194, 23658, 13069, 258, 26869, 284, 1131]`
- tokens: `['X', 'uju', ' xi', ' tib', 'aku', ' ni', ' xi', ' tsi', ' n', 'anki', ' xi', ' ch', 'à', ' èn', ' n', 'xa', ' ko', ' x', 'uta', ' xi', ' jm', 'à', ' nj', 'onite', 'a', ' mi', ' ni', ' xi', ' nea', ' kua', ' kui', ' chi', 'in', ' xi', ' m', '…']`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[236917, 31449, 40702, 48799, 13447, 4962, 40702, 494, 5399, 538, 93758, 40702, 677, 236937, 4478, 236749, 538, 16550, 6431, 1123, 9823, 40702, 673, 170061, 538, 16582, 785, 236746, 3628, 4962, 40702, 770, 236746, 165452, 46118, 8665, 495, 40702, 520, 237064]`
- tokens: `['X', 'uju', '▁xi', '▁tib', 'aku', '▁ni', '▁xi', '▁t', 'si', '▁n', 'anki', '▁xi', '▁ch', 'à', '▁è', 'n', '▁n', 'xa', '▁ko', '▁x', 'uta', '▁xi', '▁j', 'mà', '▁n', 'jon', 'ite', 'a', '▁mi', '▁ni', '▁xi', '▁ne', 'a', '▁kua', '▁kui', '▁chi', 'in', '▁xi', '▁m', '…']`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[68, 33388, 39010, 55228, 13916, 5737, 39010, 260, 4277, 307, 80495, 39010, 522, 696, 3730, 90, 307, 37680, 6205, 831, 8090, 39010, 193611, 696, 9359, 190687, 77, 4049, 5737, 39010, 498, 77, 383, 2563, 42014, 9552, 259, 39010, 287, 1456]`
- tokens: `['X', 'uju', 'Ġxi', 'Ġtib', 'aku', 'Ġni', 'Ġxi', 'Ġt', 'si', 'Ġn', 'anki', 'Ġxi', 'Ġch', 'Ãł', 'ĠÃ¨', 'n', 'Ġn', 'xa', 'Ġko', 'Ġx', 'uta', 'Ġxi', 'Ġjm', 'Ãł', 'Ġnj', 'onite', 'a', 'Ġmi', 'Ġni', 'Ġxi', 'Ġne', 'a', 'Ġk', 'ua', 'Ġkui', 'Ġchi', 'in', 'Ġxi', 'Ġm', 'âĢ¦']`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

**Mistral Large 3** — 35 tokens, round-trip ❌
- ids: `[1088, 7657, 2428, 1276, 1612, 1489, 1384, 2111, 2383, 1259, 2395, 2111, 1521, 1224, 1232, 39681, 1120, 1489, 3155, 1341, 2753, 2043, 1109, 1224, 1110, 10705, 1752, 7670, 2111, 1519, 19179, 19179, 29400, 1259, 3672]`
- tokens: `['X', 'uj', 'ux', 'it', 'ib', 'ak', 'un', 'ix', 'its', 'in', 'ank', 'ix', 'ich', 'à', 'è', 'nn', 'x', 'ak', 'ox', 'ut', 'ax', 'ij', 'm', 'à', 'n', 'jon', 'ite', 'amin', 'ix', 'ine', 'aku', 'aku', 'ichi', 'in', 'xim']`
- decoded: `Xujuxitibakunixitsinankixichàènnxakoxutaxijmànjoniteaminixineakuakuichiinxim`

**Qwen3.8** — 41 tokens, round-trip ✅
- ids: `[55, 69845, 36346, 222641, 22822, 12421, 36346, 259, 6122, 307, 1140, 72, 36346, 237046, 11094, 77, 307, 9305, 14792, 830, 15527, 36346, 92359, 6161, 307, 33035, 614, 64, 9217, 12421, 36346, 808, 64, 580, 4144, 178162, 24977, 258, 36346, 295] ...`
- tokens: `['X', 'uju', 'Ġxi', 'Ġtib', 'aku', 'Ġni', 'Ġxi', 'Ġt', 'si', 'Ġn', 'ank', 'i', 'Ġxi', 'ĠchÃł', 'ĠÃ¨', 'n', 'Ġn', 'xa', 'Ġko', 'Ġx', 'uta', 'Ġxi', 'Ġjm', 'Ãł', 'Ġn', 'jon', 'ite', 'a', 'Ġmi', 'Ġni', 'Ġxi', 'Ġne', 'a', 'Ġk', 'ua', 'Ġkui', 'Ġchi', 'in', 'Ġxi', 'Ġm'] ...`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

**DeepSeek-V4-Flash** — 43 tokens, round-trip ✅
- ids: `[58, 71596, 44357, 53395, 21296, 6157, 44357, 259, 8441, 313, 110614, 44357, 537, 3221, 7269, 80, 313, 46219, 17465, 1527, 11741, 44357, 597, 79, 3221, 313, 21125, 845, 67, 4924, 6157, 44357, 522, 67, 473, 5207, 473, 5016, 23442, 261] ...`
- tokens: `['X', 'uju', 'Ġxi', 'Ġtib', 'aku', 'Ġni', 'Ġxi', 'Ġt', 'si', 'Ġn', 'anki', 'Ġxi', 'Ġch', 'Ãł', 'ĠÃ¨', 'n', 'Ġn', 'xa', 'Ġko', 'Ġx', 'uta', 'Ġxi', 'Ġj', 'm', 'Ãł', 'Ġn', 'jon', 'ite', 'a', 'Ġmi', 'Ġni', 'Ġxi', 'Ġne', 'a', 'Ġk', 'ua', 'Ġk', 'ui', 'Ġchi', 'in'] ...`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

**GLM-5.2** — 44 tokens, round-trip ✅
- ids: `[55, 71746, 37395, 259, 579, 23492, 12782, 37395, 259, 6321, 308, 1180, 72, 37395, 521, 6362, 11417, 77, 308, 9587, 15224, 856, 15986, 37395, 94862, 6362, 308, 34000, 632, 64, 9493, 12782, 37395, 834, 64, 595, 4284, 595, 1963, 25718] ...`
- tokens: `['X', 'uju', 'Ġxi', 'Ġt', 'ib', 'aku', 'Ġni', 'Ġxi', 'Ġt', 'si', 'Ġn', 'ank', 'i', 'Ġxi', 'Ġch', 'Ãł', 'ĠÃ¨', 'n', 'Ġn', 'xa', 'Ġko', 'Ġx', 'uta', 'Ġxi', 'Ġjm', 'Ãł', 'Ġn', 'jon', 'ite', 'a', 'Ġmi', 'Ġni', 'Ġxi', 'Ġne', 'a', 'Ġk', 'ua', 'Ġk', 'ui', 'Ġchi'] ...`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[55, 98247, 51021, 258, 782, 38553, 13126, 51021, 258, 8338, 326, 1730, 72, 51021, 650, 10615, 27002, 77, 326, 23748, 26885, 1288, 26180, 51021, 712, 76, 10615, 40577, 136913, 64, 21333, 13126, 51021, 891, 64, 718, 6972, 121659, 56071, 259] ...`
- tokens: `['X', 'uju', 'Ġxi', 'Ġt', 'ib', 'aku', 'Ġni', 'Ġxi', 'Ġt', 'si', 'Ġn', 'ank', 'i', 'Ġxi', 'Ġch', 'Ãł', 'ĠÃ¨', 'n', 'Ġn', 'xa', 'Ġko', 'Ġx', 'uta', 'Ġxi', 'Ġj', 'm', 'Ãł', 'Ġnj', 'onite', 'a', 'Ġmi', 'Ġni', 'Ġxi', 'Ġne', 'a', 'Ġk', 'ua', 'Ġkui', 'Ġchi', 'in'] ...`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

**NLLB-200** — 35 tokens, round-trip ❌
- ids: `[1158, 74726, 3512, 30907, 640, 158, 3512, 27671, 807, 307, 3512, 193096, 1390, 248063, 174897, 262, 397, 2024, 3512, 61, 86207, 1083, 18, 48161, 317, 158, 3512, 8914, 4374, 4524, 1001, 12, 3512, 6, 284]`
- tokens: `['▁X', 'uju', '▁xi', '▁tib', 'aku', '▁ni', '▁xi', '▁tsi', '▁nan', 'ki', '▁xi', '▁chà', '▁è', 'n', '▁nxa', '▁ko', '▁x', 'uta', '▁xi', '▁j', 'mà', '▁nj', 'on', 'itea', '▁mi', '▁ni', '▁xi', '▁nea', '▁kua', '▁kui', '▁chi', 'in', '▁xi', '▁m', '...']`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

**ByT5 (pure byte-level)** — 106 tokens, round-trip ✅
- ids: `[91, 120, 109, 120, 35, 123, 108, 35, 119, 108, 101, 100, 110, 120, 35, 113, 108, 35, 123, 108, 35, 119, 118, 108, 35, 113, 100, 113, 110, 108, 35, 123, 108, 35, 102, 107, 198, 163, 35, 198] ...`
- tokens: `['X', 'u', 'j', 'u', ' ', 'x', 'i', ' ', 't', 'i', 'b', 'a', 'k', 'u', ' ', 'n', 'i', ' ', 'x', 'i', ' ', 't', 's', 'i', ' ', 'n', 'a', 'n', 'k', 'i', ' ', 'x', 'i', ' ', 'c', 'h', 'Ã', '\xa0', ' ', 'Ã'] ...`
- decoded: `Xuju xi tibaku ni xi tsi nanki xi chà èn nxa ko xuta xi jmà njonitea mi ni xi nea kua kui chiin xi m…`

---
### maq — Hne naja, Nne nangui ngaxni

**Source text (first 100 chars):**
> Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…

**Tachiwin (ours)** — 38 tokens, round-trip ✅
- ids: `[2470, 611, 15583, 10187, 62335, 725, 327, 2270, 43617, 2271, 337, 4696, 1544, 323, 8720, 327, 1022, 323, 1517, 2934, 46883, 668, 15585, 540, 62559, 355, 51526, 1533, 7255, 3101, 1203, 1132, 27431, 7066, 1042, 19548, 8075, 1506]`
- tokens: `['Ts', 'aĠn', 'itâĢĻ', 'yaĠs', 'inda', 'e,Ġ', 'N', 'IT', 'âĢĻY', 'AĠ', 'X', 'IĠ', 'Ãĳ', 'J', 'Ãļ', 'N', 'ĠT', 'J', 'IN', '...Ġ', 'sind', 'ay', 'anda', 'eĠ', 'âĢ¢ĠT', 'j', 'inchj', 'ÃºnĠ', 'reĠn', 'kj', 'uĠx', 'iĠb', 'e,Ġch', 'utaĠx', 'iĠx', 'Ã¡Ġkju', 'iĠki', 'âĢ¦']`
- decoded: `Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…`

**GPT-2** — 56 tokens, round-trip ✅
- ids: `[51, 11400, 13759, 447, 247, 3972, 264, 521, 3609, 11, 399, 2043, 447, 247, 44947, 30554, 6184, 239, 41, 127, 248, 45, 41852, 1268, 986, 264, 521, 323, 392, 3609, 5595, 309, 73, 8589, 73, 21356, 77, 302, 299, 74] ...`
- tokens: `['T', 'sa', 'Ġnit', 'âĢ', 'Ļ', 'ya', 'Ġs', 'ind', 'ae', ',', 'ĠN', 'IT', 'âĢ', 'Ļ', 'YA', 'ĠXI', 'ĠÃ', 'ĳ', 'J', 'Ã', 'ļ', 'N', 'ĠTJ', 'IN', '...', 'Ġs', 'ind', 'ay', 'and', 'ae', 'ĠâĢ¢', 'ĠT', 'j', 'inch', 'j', 'Ãº', 'n', 'Ġre', 'Ġn', 'k'] ...`
- decoded: `Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 46 tokens, round-trip ✅
- ids: `[51, 9258, 25719, 529, 7911, 12868, 6043, 11, 452, 964, 529, 87582, 54343, 1717, 239, 41, 71594, 45, 74057, 691, 1131, 12868, 352, 438, 6043, 7436, 350, 73, 37850, 73, 25155, 312, 80591, 8783, 38690, 387, 11, 523, 16382, 38690] ...`
- tokens: `['T', 'sa', ' nit', '’', 'ya', ' sind', 'ae', ',', ' N', 'IT', '’', 'YA', ' XI', ' �', '�', 'J', 'Ú', 'N', ' TJ', 'IN', '...', ' sind', 'ay', 'and', 'ae', ' •', ' T', 'j', 'inch', 'j', 'ún', ' re', ' nk', 'ju', ' xi', ' be', ',', ' ch', 'uta', ' xi'] ...`
- decoded: `Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…`

**GPT-4o / GPT-5.x (o200k_base)** — 43 tokens, round-trip ✅
- ids: `[51, 4578, 27054, 166813, 5029, 10202, 11, 478, 1468, 438, 55889, 76535, 96432, 41, 20136, 45, 104320, 965, 1008, 5029, 356, 119855, 7657, 353, 35311, 332, 73, 7761, 322, 18437, 4734, 26869, 413, 11, 549, 7010, 26869, 1215, 449, 22577] ...`
- tokens: `['T', 'sa', ' nit', '’ya', ' sind', 'ae', ',', ' N', 'IT', '’', 'YA', ' XI', ' Ñ', 'J', 'Ú', 'N', ' TJ', 'IN', '...', ' sind', 'ay', 'andae', ' •', ' T', 'jin', 'ch', 'j', 'ún', ' re', ' nk', 'ju', ' xi', ' be', ',', ' ch', 'uta', ' xi', ' x', 'á', ' kj'] ...`
- decoded: `Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…`

**Gemma 4** — 42 tokens, round-trip ✅
- ids: `[236774, 4834, 9666, 236858, 2373, 7679, 7393, 236764, 97037, 236858, 49011, 39429, 211499, 236863, 239403, 236797, 88129, 1204, 1390, 7679, 571, 122102, 4924, 182518, 14490, 236804, 9114, 544, 79153, 6686, 40702, 577, 236764, 677, 9823, 40702, 1123, 236898, 83969, 2450] ...`
- tokens: `['T', 'sa', '▁nit', '’', 'ya', '▁sind', 'ae', ',', '▁NIT', '’', 'YA', '▁XI', '▁Ñ', 'J', 'Ú', 'N', '▁TJ', 'IN', '...', '▁sind', 'ay', 'andae', '▁•', '▁Tj', 'inch', 'j', 'ún', '▁re', '▁nk', 'ju', '▁xi', '▁be', ',', '▁ch', 'uta', '▁xi', '▁x', 'á', '▁kj', 'ui'] ...`
- decoded: `Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[64, 6723, 15039, 106370, 5725, 14373, 24, 448, 1688, 524, 68375, 52945, 109721, 54, 28652, 58, 85007, 952, 1043, 5725, 409, 6416, 81, 4754, 350, 45999, 334, 86, 7457, 348, 79052, 6658, 39010, 446, 24, 522, 8090, 39010, 831, 463] ...`
- tokens: `['T', 'sa', 'Ġnit', 'âĢĻya', 'Ġsind', 'ae', ',', 'ĠN', 'IT', 'âĢĻ', 'YA', 'ĠXI', 'ĠÃĳ', 'J', 'Ãļ', 'N', 'ĠTJ', 'IN', '...', 'Ġsind', 'ay', 'anda', 'e', 'ĠâĢ¢', 'ĠT', 'jin', 'ch', 'j', 'Ãºn', 'Ġre', 'Ġnk', 'ju', 'Ġxi', 'Ġbe', ',', 'Ġch', 'uta', 'Ġxi', 'Ġx', 'Ã¡'] ...`
- decoded: `Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…`

**Mistral Large 3** — 41 tokens, round-trip ❌
- ids: `[64680, 1271, 1532, 1288, 1629, 10539, 45730, 23921, 13339, 1073, 1209, 1074, 1218, 15913, 1074, 3174, 1791, 1913, 1629, 1417, 6665, 1101, 1084, 54464, 1331, 1106, 1250, 1110, 2358, 89773, 2428, 23336, 1044, 1331, 1341, 2753, 2111, 1225, 1107, 5517] ...`
- tokens: `['Ts', 'an', 'ity', 'as', 'ind', 'ae', ',N', 'ITY', 'AX', 'I', 'Ñ', 'J', 'Ú', 'NT', 'J', 'IN', '..', '.s', 'ind', 'ay', 'anda', 'e', 'T', 'jin', 'ch', 'j', 'ú', 'n', 'ren', 'kj', 'ux', 'ibe', ',', 'ch', 'ut', 'ax', 'ix', 'á', 'k', 'ju'] ...`
- decoded: `Tsanityasindae,NITYAXIÑJÚNTJIN...sindayandaeTjinchjúnrenkjuxibe,chutaxixákjuiki`

**Qwen3.8** — 45 tokens, round-trip ✅
- ids: `[51, 8808, 23913, 515, 7509, 12223, 5734, 11, 443, 922, 515, 83493, 51454, 1624, 239, 41, 68113, 45, 70476, 669, 1076, 12223, 347, 429, 5734, 7061, 345, 73, 35532, 73, 23422, 311, 76754, 8350, 36346, 381, 11, 509, 15527, 36346] ...`
- tokens: `['T', 'sa', 'Ġnit', 'âĢĻ', 'ya', 'Ġsind', 'ae', ',', 'ĠN', 'IT', 'âĢĻ', 'YA', 'ĠXI', 'ĠÃ', 'ĳ', 'J', 'Ãļ', 'N', 'ĠTJ', 'IN', '...', 'Ġsind', 'ay', 'and', 'ae', 'ĠâĢ¢', 'ĠT', 'j', 'inch', 'j', 'Ãºn', 'Ġre', 'Ġnk', 'ju', 'Ġxi', 'Ġbe', ',', 'Ġch', 'uta', 'Ġxi'] ...`
- decoded: `Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…`

**DeepSeek-V4-Flash** — 47 tokens, round-trip ✅
- ids: `[54, 12872, 11660, 442, 4789, 12015, 3814, 14, 471, 2992, 442, 69970, 46931, 1067, 242, 44, 61767, 48, 69922, 1922, 1613, 12015, 386, 458, 3814, 2397, 330, 48839, 348, 76, 17010, 322, 313, 77, 13326, 44357, 366, 14, 537, 11741] ...`
- tokens: `['T', 'sa', 'Ġnit', 'âĢĻ', 'ya', 'Ġsind', 'ae', ',', 'ĠN', 'IT', 'âĢĻ', 'YA', 'ĠXI', 'ĠÃ', 'ĳ', 'J', 'Ãļ', 'N', 'ĠTJ', 'IN', '...', 'Ġsind', 'ay', 'and', 'ae', 'ĠâĢ¢', 'ĠT', 'jin', 'ch', 'j', 'Ãºn', 'Ġre', 'Ġn', 'k', 'ju', 'Ġxi', 'Ġbe', ',', 'Ġch', 'uta'] ...`
- decoded: `Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…`

**GLM-5.2** — 46 tokens, round-trip ✅
- ids: `[51, 9078, 24615, 527, 7755, 12577, 5918, 11, 451, 952, 527, 85764, 52889, 1683, 239, 41, 69969, 45, 72395, 687, 1112, 12577, 352, 437, 5918, 7288, 350, 73, 36559, 73, 24111, 312, 78852, 8612, 37395, 387, 11, 521, 15986, 37395] ...`
- tokens: `['T', 'sa', 'Ġnit', 'âĢĻ', 'ya', 'Ġsind', 'ae', ',', 'ĠN', 'IT', 'âĢĻ', 'YA', 'ĠXI', 'ĠÃ', 'ĳ', 'J', 'Ãļ', 'N', 'ĠTJ', 'IN', '...', 'Ġsind', 'ay', 'and', 'ae', 'ĠâĢ¢', 'ĠT', 'j', 'inch', 'j', 'Ãºn', 'Ġre', 'Ġnk', 'ju', 'Ġxi', 'Ġbe', ',', 'Ġch', 'uta', 'Ġxi'] ...`
- decoded: `Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…`

**Kimi K2.6** — 46 tokens, round-trip ✅
- ids: `[51, 12140, 37606, 553, 8903, 49002, 6629, 11, 575, 1380, 553, 101555, 85022, 3648, 239, 41, 114739, 45, 82336, 890, 1614, 49002, 385, 516, 6629, 18455, 377, 58782, 409, 73, 53070, 333, 127560, 20009, 51021, 413, 11, 650, 26180, 51021] ...`
- tokens: `['T', 'sa', 'Ġnit', 'âĢĻ', 'ya', 'Ġsind', 'ae', ',', 'ĠN', 'IT', 'âĢĻ', 'YA', 'ĠXI', 'ĠÃ', 'ĳ', 'J', 'Ãļ', 'N', 'ĠTJ', 'IN', '...', 'Ġsind', 'ay', 'and', 'ae', 'ĠâĢ¢', 'ĠT', 'jin', 'ch', 'j', 'Ãºn', 'Ġre', 'Ġnk', 'ju', 'Ġxi', 'Ġbe', ',', 'Ġch', 'uta', 'Ġxi'] ...`
- decoded: `Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…`

**NLLB-200** — 44 tokens, round-trip ❌
- ids: `[57683, 8231, 3, 115, 60715, 248061, 248079, 84, 10060, 3, 37817, 104375, 10848, 248194, 250039, 248098, 109, 248194, 44, 284, 6824, 88, 1273, 248061, 2572, 109, 8243, 65, 248086, 1942, 272, 1368, 488, 3512, 280, 248079, 1514, 71, 3512, 31718] ...`
- tokens: `['▁Tsa', '▁nit', '<unk>', 'ya', '▁sinda', 'e', ',', '▁N', 'IT', '<unk>', 'YA', '▁XI', '▁Ñ', 'J', 'Ú', 'N', '▁T', 'J', 'IN', '...', '▁sind', 'ay', 'anda', 'e', '▁•', '▁T', 'jin', 'ch', 'j', 'ún', '▁re', '▁nk', 'ju', '▁xi', '▁be', ',', '▁chu', 'ta', '▁xi', '▁xá'] ...`
- decoded: `Tsa nit<unk>ya sindae, NIT<unk>YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá…`

**ByT5 (pure byte-level)** — 113 tokens, round-trip ✅
- ids: `[87, 118, 100, 35, 113, 108, 119, 229, 131, 156, 124, 100, 35, 118, 108, 113, 103, 100, 104, 47, 35, 81, 76, 87, 229, 131, 156, 92, 68, 35, 91, 76, 35, 198, 148, 77, 198, 157, 81, 35] ...`
- tokens: `['T', 's', 'a', ' ', 'n', 'i', 't', 'â', '\x80', '\x99', 'y', 'a', ' ', 's', 'i', 'n', 'd', 'a', 'e', ',', ' ', 'N', 'I', 'T', 'â', '\x80', '\x99', 'Y', 'A', ' ', 'X', 'I', ' ', 'Ã', '\x91', 'J', 'Ã', '\x9a', 'N', ' '] ...`
- decoded: `Tsa nit’ya sindae, NIT’YA XI ÑJÚN TJIN... sindayandae • Tjinchjún re nkju xi be, chuta xi xá kjui ki…`

---
### vmy — Enre naxinanda nguifi

**Source text (first 100 chars):**
> Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…

**Tachiwin (ours)** — 44 tokens, round-trip ✅
- ids: `[1649, 622, 20779, 1105, 805, 668, 9697, 1880, 652, 674, 764, 5222, 323, 9236, 1544, 323, 3241, 1241, 318, 1022, 323, 24596, 322, 59795, 12900, 1158, 674, 4989, 1097, 4738, 764, 2015, 1649, 9827, 587, 2252, 355, 2122, 355, 1533] ...`
- tokens: `['Ju', 'si', 'anĠng', 'aĠv', 'end', 'ay', 'aĠyoj', 'oĠch', 'ut', 'ax', 'Ã¡Ġ', 'NT', 'J', 'OĠ', 'Ãĳ', 'J', 'UN', 'ĠJ', 'E', 'ĠT', 'J', 'IJ', 'I', 'ĠNI', 'ĠngaĠk', 'jo', 'ax', 'kÃº', 'nĠn', 'div', 'Ã¡Ġ', '...', 'Ju', 'siâĢĻ', 'anĠ', 'Nt', 'j', 'oĠÃ±', 'j', 'ÃºnĠ'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…`

**GPT-2** — 55 tokens, round-trip ✅
- ids: `[41, 385, 666, 299, 4908, 10817, 11729, 27406, 7639, 442, 315, 897, 6557, 24563, 45006, 6184, 239, 41, 4944, 449, 36, 41852, 23852, 40, 24947, 299, 4908, 479, 7639, 897, 74, 21356, 77, 299, 7146, 6557, 2644, 41, 385, 72] ...`
- tokens: `['J', 'us', 'ian', 'Ġn', 'ga', 'Ġvend', 'aya', 'Ġyo', 'jo', 'Ġch', 'ut', 'ax', 'Ã¡', 'ĠNT', 'JO', 'ĠÃ', 'ĳ', 'J', 'UN', 'ĠJ', 'E', 'ĠTJ', 'IJ', 'I', 'ĠNI', 'Ġn', 'ga', 'Ġk', 'jo', 'ax', 'k', 'Ãº', 'n', 'Ġn', 'div', 'Ã¡', 'Ġ...', 'J', 'us', 'i'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 47 tokens, round-trip ✅
- ids: `[41, 355, 1122, 94246, 19189, 12874, 30596, 7453, 523, 332, 710, 1995, 18125, 27237, 1717, 239, 41, 1899, 71430, 350, 46164, 46164, 42601, 94246, 597, 7453, 710, 74, 25155, 15953, 344, 1995, 2564, 41, 53913, 88161, 452, 83, 7453, 1717] ...`
- tokens: `['J', 'us', 'ian', ' nga', ' vend', 'aya', ' yo', 'jo', ' ch', 'ut', 'ax', 'á', ' NT', 'JO', ' �', '�', 'J', 'UN', ' JE', ' T', 'JI', 'JI', ' NI', ' nga', ' k', 'jo', 'ax', 'k', 'ún', ' nd', 'iv', 'á', ' ...', 'J', 'usi', '’an', ' N', 't', 'jo', ' �'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…`

**GPT-4o / GPT-5.x (o200k_base)** — 42 tokens, round-trip ✅
- ids: `[41, 385, 1200, 5111, 10593, 5094, 7243, 4379, 127588, 1362, 449, 31980, 39543, 96432, 41, 2926, 68937, 353, 77200, 77200, 48630, 5111, 148236, 1362, 74, 7761, 297, 862, 449, 2550, 41, 9955, 33653, 54203, 4379, 47973, 73, 7761, 353, 73] ...`
- tokens: `['J', 'us', 'ian', ' nga', ' vend', 'aya', ' yo', 'jo', ' chut', 'ax', 'á', ' NT', 'JO', ' Ñ', 'J', 'UN', ' JE', ' T', 'JI', 'JI', ' NI', ' nga', ' kjo', 'ax', 'k', 'ún', ' n', 'div', 'á', ' ...', 'J', 'usi', '’an', ' Nt', 'jo', ' ñ', 'j', 'ún', ' T', 'j'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…`

**Gemma 4** — 42 tokens, round-trip ✅
- ids: `[236863, 215349, 14072, 10939, 4451, 570, 29022, 128415, 1124, 236898, 24505, 27651, 211499, 134770, 47795, 558, 70243, 70243, 32426, 14072, 620, 5400, 1124, 236767, 9114, 19783, 648, 236898, 3729, 236863, 11822, 236858, 508, 200133, 5400, 131079, 236804, 9114, 558, 17283] ...`
- tokens: `['J', 'usian', '▁nga', '▁vend', 'aya', '▁y', 'ojo', '▁chut', 'ax', 'á', '▁NT', 'JO', '▁Ñ', 'JUN', '▁JE', '▁T', 'JI', 'JI', '▁NI', '▁nga', '▁k', 'jo', 'ax', 'k', 'ún', '▁nd', 'iv', 'á', '▁...', 'J', 'usi', '’', 'an', '▁Nt', 'jo', '▁ñ', 'j', 'ún', '▁T', 'jas'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…`

**Meta Muse Glimmer** — 42 tokens, round-trip ✅
- ids: `[54, 338, 1032, 11849, 15672, 5199, 18686, 4540, 168857, 842, 463, 34597, 50479, 109721, 54, 3092, 75223, 350, 61304, 61304, 74186, 11849, 112787, 842, 87, 7457, 307, 780, 463, 2599, 54, 11613, 49580, 130927, 4540, 131440, 86, 7457, 350, 14484] ...`
- tokens: `['J', 'us', 'ian', 'Ġnga', 'Ġvend', 'aya', 'Ġyo', 'jo', 'Ġchut', 'ax', 'Ã¡', 'ĠNT', 'JO', 'ĠÃĳ', 'J', 'UN', 'ĠJE', 'ĠT', 'JI', 'JI', 'ĠNI', 'Ġnga', 'Ġkjo', 'ax', 'k', 'Ãºn', 'Ġn', 'div', 'Ã¡', 'Ġ...', 'J', 'usi', 'âĢĻan', 'ĠNt', 'jo', 'ĠÃ±', 'j', 'Ãºn', 'ĠT', 'jas'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…`

**Mistral Large 3** — 48 tokens, round-trip ❌
- ids: `[1074, 1374, 1911, 1716, 1430, 1474, 1417, 1417, 3659, 4561, 1341, 2753, 1225, 15913, 128992, 1209, 1074, 8929, 1074, 4321, 1074, 1073, 1074, 3174, 33310, 1489, 4375, 2753, 1107, 1250, 1110, 1298, 1354, 1225, 2880, 1074, 1374, 1911, 1078, 1116] ...`
- tokens: `['J', 'us', 'ian', 'ng', 'av', 'end', 'ay', 'ay', 'oj', 'och', 'ut', 'ax', 'á', 'NT', 'JO', 'Ñ', 'J', 'UN', 'J', 'ET', 'J', 'I', 'J', 'IN', 'Ing', 'ak', 'jo', 'ax', 'k', 'ú', 'n', 'nd', 'iv', 'á', '...', 'J', 'us', 'ian', 'N', 't'] ...`
- decoded: `JusianngavendayayojochutaxáNTJOÑJUNJETJIJINIngakjoaxkúnndivá...JusianNtjoñjúnTjasje`

**Qwen3.8** — 47 tokens, round-trip ✅
- ids: `[41, 350, 1068, 89940, 18109, 12227, 28534, 7078, 509, 330, 686, 1886, 17132, 25310, 1624, 239, 41, 1797, 67950, 345, 43559, 43559, 40127, 89940, 580, 7078, 686, 74, 23422, 15124, 340, 1886, 2423, 41, 51036, 84057, 443, 83, 7078, 1624] ...`
- tokens: `['J', 'us', 'ian', 'Ġnga', 'Ġvend', 'aya', 'Ġyo', 'jo', 'Ġch', 'ut', 'ax', 'Ã¡', 'ĠNT', 'JO', 'ĠÃ', 'ĳ', 'J', 'UN', 'ĠJE', 'ĠT', 'JI', 'JI', 'ĠNI', 'Ġnga', 'Ġk', 'jo', 'ax', 'k', 'Ãºn', 'Ġnd', 'iv', 'Ã¡', 'Ġ...', 'J', 'usi', 'âĢĻan', 'ĠN', 't', 'jo', 'ĠÃ'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…`

**DeepSeek-V4-Flash** — 47 tokens, round-trip ✅
- ids: `[44, 349, 976, 6503, 19581, 10237, 48748, 7079, 537, 333, 1325, 973, 37348, 49621, 1067, 242, 44, 6901, 58233, 69922, 53332, 43, 67726, 6503, 473, 7079, 1325, 77, 17010, 39350, 340, 973, 4588, 44, 27364, 442, 276, 471, 86, 7079] ...`
- tokens: `['J', 'us', 'ian', 'Ġnga', 'Ġvend', 'aya', 'Ġyo', 'jo', 'Ġch', 'ut', 'ax', 'Ã¡', 'ĠNT', 'JO', 'ĠÃ', 'ĳ', 'J', 'UN', 'ĠJE', 'ĠTJ', 'IJ', 'I', 'ĠNI', 'Ġnga', 'Ġk', 'jo', 'ax', 'k', 'Ãºn', 'Ġnd', 'iv', 'Ã¡', 'Ġ...', 'J', 'usi', 'âĢĻ', 'an', 'ĠN', 't', 'jo'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…`

**GLM-5.2** — 47 tokens, round-trip ✅
- ids: `[41, 355, 1103, 92365, 18639, 12583, 29385, 7305, 521, 332, 706, 1953, 17633, 26064, 1683, 239, 41, 1861, 69806, 350, 44798, 44798, 41266, 92365, 595, 7305, 706, 74, 24111, 15569, 344, 1953, 2503, 41, 52464, 86340, 451, 83, 7305, 1683] ...`
- tokens: `['J', 'us', 'ian', 'Ġnga', 'Ġvend', 'aya', 'Ġyo', 'jo', 'Ġch', 'ut', 'ax', 'Ã¡', 'ĠNT', 'JO', 'ĠÃ', 'ĳ', 'J', 'UN', 'ĠJE', 'ĠT', 'JI', 'JI', 'ĠNI', 'Ġnga', 'Ġk', 'jo', 'ax', 'k', 'Ãºn', 'Ġnd', 'iv', 'Ã¡', 'Ġ...', 'J', 'usi', 'âĢĻan', 'ĠN', 't', 'jo', 'ĠÃ'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…`

**Kimi K2.6** — 46 tokens, round-trip ✅
- ids: `[41, 469, 1732, 8901, 23541, 11378, 364, 28597, 650, 358, 1099, 3187, 31703, 68230, 3648, 239, 41, 2751, 155849, 377, 80459, 80459, 90123, 8901, 718, 18405, 1099, 74, 53070, 19997, 634, 3187, 6118, 41, 42664, 160486, 103248, 18405, 3648, 109] ...`
- tokens: `['J', 'us', 'ian', 'Ġnga', 'Ġvend', 'aya', 'Ġy', 'ojo', 'Ġch', 'ut', 'ax', 'Ã¡', 'ĠNT', 'JO', 'ĠÃ', 'ĳ', 'J', 'UN', 'ĠJE', 'ĠT', 'JI', 'JI', 'ĠNI', 'Ġnga', 'Ġk', 'jo', 'ax', 'k', 'Ãºn', 'Ġnd', 'iv', 'Ã¡', 'Ġ...', 'J', 'usi', 'âĢĻan', 'ĠNt', 'jo', 'ĠÃ', '±'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…`

**NLLB-200** — 42 tokens, round-trip ❌
- ids: `[156, 1104, 4, 295, 7976, 506, 533, 638, 1514, 181161, 248140, 94204, 103294, 10848, 248194, 17340, 156, 248100, 109, 157410, 157410, 81216, 295, 26614, 24875, 77239, 964, 11788, 622, 248194, 1104, 3, 4, 7421, 638, 2407, 248086, 1942, 109, 1846] ...`
- tokens: `['▁J', 'usi', 'an', '▁nga', '▁vend', 'aya', '▁yo', 'jo', '▁chu', 'tax', 'á', '▁NT', 'JO', '▁Ñ', 'J', 'UN', '▁J', 'E', '▁T', 'JI', 'JI', '▁NI', '▁nga', '▁kjo', 'ax', 'kún', '▁ndi', 'vá', '▁...', 'J', 'usi', '<unk>', 'an', '▁Nt', 'jo', '▁ñ', 'j', 'ún', '▁T', 'jas'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi<unk>an Ntjo ñjún Tj…`

**ByT5 (pure byte-level)** — 111 tokens, round-trip ✅
- ids: `[77, 120, 118, 108, 100, 113, 35, 113, 106, 100, 35, 121, 104, 113, 103, 100, 124, 100, 35, 124, 114, 109, 114, 35, 102, 107, 120, 119, 100, 123, 198, 164, 35, 81, 87, 77, 82, 35, 198, 148] ...`
- tokens: `['J', 'u', 's', 'i', 'a', 'n', ' ', 'n', 'g', 'a', ' ', 'v', 'e', 'n', 'd', 'a', 'y', 'a', ' ', 'y', 'o', 'j', 'o', ' ', 'c', 'h', 'u', 't', 'a', 'x', 'Ã', '¡', ' ', 'N', 'T', 'J', 'O', ' ', 'Ã', '\x91'] ...`
- decoded: `Jusian nga vendaya yojo chutaxá NTJO ÑJUN JE TJIJI NI nga kjoaxkún ndivá ...Jusi’an Ntjo ñjún Tjasje…`

---
### mau — Én‑ná

**Source text (first 100 chars):**
> KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…

**Tachiwin (ours)** — 45 tokens, round-trip ✅
- ids: `[324, 34561, 551, 1062, 2733, 337, 3301, 333, 4934, 338, 2271, 682, 3804, 571, 23010, 562, 59018, 1205, 919, 3804, 4304, 28302, 2224, 346, 3857, 6367, 355, 889, 7862, 4906, 546, 824, 2356, 919, 639, 7862, 2343, 1998, 1633, 6367] ...`
- tokens: `['K', 'JO', 'Ì±', 'ĠA', 'Ì±Ġ', 'X', 'Ãģ', 'T', 'Ãį', 'Y', 'AĠ', 'âĢĳ', 'ĠX', 'it', 'ÃŃjn', 'at', 'ÃŃtjÃ²n', '.ĠJ', 'Ã¨', 'ĠX', 'oÌ±Ġn', 'bÃ©', 'têŀĮ', 'a', 'inĠx', 'oÌ±Ġk', 'j', 'iĠk', 'oÌ±Ġ', 'aÌ±Ġs', 'êŀĮ', 'Ã¬', 'nĠj', 'Ã¨', 'Ġk', 'oÌ±Ġ', 'aÌ±Ġx', 'Ã¡k', 'aÌ±Ġ', 'oÌ±Ġk'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

**GPT-2** — 86 tokens, round-trip ✅
- ids: `[42, 45006, 136, 109, 317, 136, 109, 1395, 127, 223, 51, 38638, 44947, 564, 239, 1395, 270, 8836, 73, 32353, 8836, 83, 73, 127, 110, 77, 13, 449, 14064, 1395, 78, 136, 109, 299, 65, 25125, 166, 252, 234, 391] ...`
- tokens: `['K', 'JO', 'Ì', '±', 'ĠA', 'Ì', '±', 'ĠX', 'Ã', 'ģ', 'T', 'Ãį', 'YA', 'ĠâĢ', 'ĳ', 'ĠX', 'it', 'ÃŃ', 'j', 'nat', 'ÃŃ', 't', 'j', 'Ã', '²', 'n', '.', 'ĠJ', 'Ã¨', 'ĠX', 'o', 'Ì', '±', 'Ġn', 'b', 'Ã©t', 'ê', 'ŀ', 'Į', 'ain'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 78 tokens, round-trip ✅
- ids: `[42, 27237, 136, 109, 362, 136, 109, 1630, 44801, 51, 53320, 87582, 639, 239, 1630, 275, 2483, 73, 34397, 16485, 73, 22980, 77, 13, 622, 4558, 1630, 78, 136, 109, 17062, 10515, 166, 252, 234, 467, 98121, 136, 109, 597] ...`
- tokens: `['K', 'JO', '�', '�', ' A', '�', '�', ' X', 'Á', 'T', 'Í', 'YA', ' �', '�', ' X', 'it', 'í', 'j', 'nat', 'ít', 'j', 'ò', 'n', '.', ' J', 'è', ' X', 'o', '�', '�', ' nb', 'ét', '�', '�', '�', 'ain', ' xo', '�', '�', ' k'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

**GPT-4o / GPT-5.x (o200k_base)** — 74 tokens, round-trip ✅
- ids: `[42, 39543, 136, 109, 355, 136, 109, 2127, 175066, 8463, 55889, 559, 239, 2127, 192872, 19272, 266, 5348, 73, 25252, 13, 643, 957, 2127, 78, 136, 109, 28791, 3913, 166, 252, 234, 524, 46871, 136, 109, 372, 4133, 3194, 136] ...`
- tokens: `['K', 'JO', '�', '�', ' A', '�', '�', ' X', 'ÁT', 'Í', 'YA', ' �', '�', ' X', 'ití', 'jn', 'at', 'ít', 'j', 'òn', '.', ' J', 'è', ' X', 'o', '�', '�', ' nb', 'ét', '�', '�', '�', 'ain', ' xo', '�', '�', ' k', 'ji', ' ko', '�'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

**Gemma 4** — 59 tokens, round-trip ✅
- ids: `[236855, 27651, 244289, 562, 244289, 1684, 238291, 236774, 238999, 49011, 236743, 240556, 1684, 509, 122732, 13915, 5391, 236804, 15950, 236761, 730, 237022, 1684, 236748, 244289, 41271, 3619, 243265, 662, 78584, 244289, 620, 5573, 6431, 244289, 496, 244289, 503, 243265, 40178] ...`
- tokens: `['K', 'JO', '̱', '▁A', '̱', '▁X', 'Á', 'T', 'Í', 'YA', '▁', '‑', '▁X', 'it', 'íj', 'nat', 'ít', 'j', 'òn', '.', '▁J', 'è', '▁X', 'o', '̱', '▁nb', 'ét', 'ꞌ', 'ain', '▁xo', '̱', '▁k', 'ji', '▁ko', '̱', '▁a', '̱', '▁s', 'ꞌ', 'ìn'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

**Meta Muse Glimmer** — 73 tokens, round-trip ✅
- ids: `[55, 50479, 147, 122, 352, 147, 122, 1475, 100052, 16302, 68375, 543, 239, 1475, 85848, 28418, 265, 3555, 86, 10440, 26, 605, 1459, 177391, 147, 122, 35542, 3184, 177, 252, 234, 570, 56065, 147, 122, 383, 3600, 6205, 147, 122] ...`
- tokens: `['K', 'JO', 'Ì', '±', 'ĠA', 'Ì', '±', 'ĠX', 'ÃģT', 'Ãį', 'YA', 'ĠâĢ', 'ĳ', 'ĠX', 'itÃŃ', 'jn', 'at', 'ÃŃt', 'j', 'Ã²n', '.', 'ĠJ', 'Ã¨', 'ĠXo', 'Ì', '±', 'Ġnb', 'Ã©t', 'ê', 'ŀ', 'Į', 'ain', 'Ġxo', 'Ì', '±', 'Ġk', 'ji', 'Ġko', 'Ì', '±'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

**Mistral Large 3** — 38 tokens, round-trip ❌
- ids: `[1075, 128992, 13339, 1193, 1084, 1205, 1089, 13339, 1276, 1237, 1106, 12876, 1237, 117041, 1242, 1110, 13028, 1232, 1088, 1263, 1098, 1233, 3108, 1120, 1662, 1106, 8003, 1288, 1236, 26066, 1232, 3505, 2753, 1225, 3002, 14895, 11671, 24829]`
- tokens: `['K', 'JO', 'AX', 'Á', 'T', 'Í', 'Y', 'AX', 'it', 'í', 'j', 'nat', 'í', 'tj', 'ò', 'n', '.J', 'è', 'X', 'on', 'b', 'é', 'tain', 'x', 'ok', 'j', 'iko', 'as', 'ì', 'nj', 'è', 'ko', 'ax', 'á', 'ka', 'oko', 'anya', 'onn']`
- decoded: `KJOAXÁTÍYAXitíjnatítjòn.JèXonbétainxokjikoasìnjèkoaxákaokoanyaonn`

**Qwen3.8** — 73 tokens, round-trip ✅
- ids: `[42, 25310, 136, 109, 357, 136, 109, 1543, 163032, 50467, 83493, 618, 239, 1543, 275, 2347, 73, 32194, 15621, 73, 150243, 13, 604, 4311, 235133, 136, 109, 16159, 9996, 166, 252, 234, 456, 93677, 136, 109, 580, 7508, 14792, 136] ...`
- tokens: `['K', 'JO', 'Ì', '±', 'ĠA', 'Ì', '±', 'ĠX', 'ÃģT', 'Ãį', 'YA', 'ĠâĢ', 'ĳ', 'ĠX', 'it', 'ÃŃ', 'j', 'nat', 'ÃŃt', 'j', 'Ã²n', '.', 'ĠJ', 'Ã¨', 'ĠXo', 'Ì', '±', 'Ġnb', 'Ã©t', 'ê', 'ŀ', 'Į', 'ain', 'Ġxo', 'Ì', '±', 'Ġk', 'ji', 'Ġko', 'Ì'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

**DeepSeek-V4-Flash** — 77 tokens, round-trip ✅
- ids: `[45, 49621, 139, 112, 334, 139, 112, 2137, 28064, 54, 34004, 69970, 663, 242, 2137, 279, 1033, 76, 38928, 11334, 76, 70348, 16, 552, 2666, 2137, 81, 139, 112, 90662, 6996, 169, 255, 237, 499, 1527, 81, 139, 112, 473] ...`
- tokens: `['K', 'JO', 'Ì', '±', 'ĠA', 'Ì', '±', 'ĠX', 'Ãģ', 'T', 'Ãį', 'YA', 'ĠâĢ', 'ĳ', 'ĠX', 'it', 'ÃŃ', 'j', 'nat', 'ÃŃt', 'j', 'Ã²n', '.', 'ĠJ', 'Ã¨', 'ĠX', 'o', 'Ì', '±', 'Ġnb', 'Ã©t', 'ê', 'ŀ', 'Į', 'ain', 'Ġx', 'o', 'Ì', '±', 'Ġk'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

**GLM-5.2** — 64 tokens, round-trip ✅
- ids: `[42, 26064, 151505, 362, 151505, 1599, 43451, 51, 51877, 85764, 636, 239, 1599, 275, 2426, 73, 33137, 16081, 73, 128595, 13, 619, 4458, 1599, 78, 151505, 16632, 10297, 166, 252, 234, 466, 96210, 151505, 595, 7754, 15224, 151505, 264, 151505] ...`
- tokens: `['K', 'JO', 'Ì±', 'ĠA', 'Ì±', 'ĠX', 'Ãģ', 'T', 'Ãį', 'YA', 'ĠâĢ', 'ĳ', 'ĠX', 'it', 'ÃŃ', 'j', 'nat', 'ÃŃt', 'j', 'Ã²n', '.', 'ĠJ', 'Ã¨', 'ĠX', 'o', 'Ì±', 'Ġnb', 'Ã©t', 'ê', 'ŀ', 'Į', 'ain', 'Ġxo', 'Ì±', 'Ġk', 'ji', 'Ġko', 'Ì±', 'Ġa', 'Ì±'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

**Kimi K2.6** — 80 tokens, round-trip ✅
- ids: `[42, 68230, 136, 109, 401, 136, 109, 2652, 77199, 51, 123744, 101555, 884, 239, 2652, 277, 3831, 73, 27123, 26309, 73, 19306, 77, 13, 901, 7792, 2652, 78, 136, 109, 29356, 21929, 166, 252, 234, 538, 1288, 78, 136, 109] ...`
- tokens: `['K', 'JO', 'Ì', '±', 'ĠA', 'Ì', '±', 'ĠX', 'Ãģ', 'T', 'Ãį', 'YA', 'ĠâĢ', 'ĳ', 'ĠX', 'it', 'ÃŃ', 'j', 'nat', 'ÃŃt', 'j', 'Ã²', 'n', '.', 'ĠJ', 'Ã¨', 'ĠX', 'o', 'Ì', '±', 'Ġnb', 'Ã©t', 'ê', 'ŀ', 'Į', 'ain', 'Ġx', 'o', 'Ì', '±'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

**NLLB-200** — 55 tokens, round-trip ❌
- ids: `[98, 103294, 249052, 70, 249052, 1158, 249855, 248102, 249957, 37817, 64722, 1158, 148449, 1043, 20, 2105, 248086, 6227, 248075, 156, 248256, 48884, 249052, 179679, 2610, 252109, 23188, 8653, 249052, 8, 320, 262, 249052, 9, 249052, 10, 252109, 5360, 103836, 262] ...`
- tokens: `['▁K', 'JO', '̱', '▁A', '̱', '▁X', 'Á', 'T', 'Í', 'YA', '▁‐', '▁X', 'ití', 'jn', 'at', 'ít', 'j', 'òn', '.', '▁J', 'è', '▁Xo', '̱', '▁nb', 'ét', 'ꞌ', 'ain', '▁xo', '̱', '▁k', 'ji', '▁ko', '̱', '▁a', '̱', '▁s', 'ꞌ', 'ìn', '▁jè', '▁ko'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‐ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

**ByT5 (pure byte-level)** — 131 tokens, round-trip ✅
- ids: `[78, 77, 82, 207, 180, 35, 68, 207, 180, 35, 91, 198, 132, 87, 198, 144, 92, 68, 35, 229, 131, 148, 35, 91, 108, 119, 198, 176, 109, 113, 100, 119, 198, 176, 119, 109, 198, 181, 113, 49] ...`
- tokens: `['K', 'J', 'O', 'Ì', '±', ' ', 'A', 'Ì', '±', ' ', 'X', 'Ã', '\x81', 'T', 'Ã', '\x8d', 'Y', 'A', ' ', 'â', '\x80', '\x91', ' ', 'X', 'i', 't', 'Ã', '\xad', 'j', 'n', 'a', 't', 'Ã', '\xad', 't', 'j', 'Ã', '²', 'n', '.'] ...`
- decoded: `KJO̱ A̱ XÁTÍYA ‑ Xitíjnatítjòn. Jè Xo̱ nbétꞌain xo̱ kji ko̱ a̱ sꞌìn jè ko̱ a̱ xáka̱ o̱ ko̱ a̱ nyaonn…`

---
### mto — Ayöök

**Source text (first 100 chars):**
> ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…

**Tachiwin (ours)** — 42 tokens, round-trip ✅
- ids: `[7027, 770, 356, 22524, 597, 3829, 2036, 642, 8754, 889, 959, 729, 22524, 3631, 959, 361, 18477, 17716, 3829, 8630, 635, 61270, 960, 18895, 10999, 978, 22524, 597, 3829, 356, 37563, 9159, 2953, 355, 4977, 577, 4650, 1822, 910, 635] ...`
- tokens: `['tiĠj', 'Ã¶', 'k', 'Ã¯t', 'Ġj', 'atsĠ', 'jaĠ', 'mo', 'okĠt', 'iĠk', 'oâĢĻ', 'oj', 'Ã¯t', 'Ġto', 'oâĢĻ', 'p', 'aâĢĻy', 'Ã¯Ġj', 'atsĠ', 'weâĢĻ', 'em', 'jiĠj', 'ya', 'aâĢĻk', 'ĠyoâĢĻ', 'oy', 'Ã¯t', 'Ġj', 'atsĠ', 'k', 'opk', 'Ã¯j', 'xm', 'j', 'yÃ¤', 'âĢĻ', 'yat', ',Ġw', 'eâĢĻ', 'em'] ...`
- decoded: `ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…`

**GPT-2** — 68 tokens, round-trip ✅
- ids: `[20259, 474, 9101, 74, 26884, 83, 474, 1381, 45091, 285, 566, 46668, 41727, 447, 247, 13210, 26884, 83, 1165, 447, 247, 8957, 447, 247, 88, 26884, 474, 1381, 356, 447, 247, 368, 7285, 474, 3972, 64, 447, 247, 74, 27406] ...`
- tokens: `['ti', 'Ġj', 'Ã¶', 'k', 'Ã¯', 't', 'Ġj', 'ats', 'Ġja', 'Ġm', 'ook', 'Ġti', 'Ġko', 'âĢ', 'Ļ', 'oj', 'Ã¯', 't', 'Ġtoo', 'âĢ', 'Ļ', 'pa', 'âĢ', 'Ļ', 'y', 'Ã¯', 'Ġj', 'ats', 'Ġwe', 'âĢ', 'Ļ', 'em', 'ji', 'Ġj', 'ya', 'a', 'âĢ', 'Ļ', 'k', 'Ġyo'] ...`
- decoded: `ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 55 tokens, round-trip ✅
- ids: `[10462, 503, 77891, 38672, 83, 503, 1900, 12203, 296, 1982, 9165, 15593, 529, 21963, 38672, 83, 2288, 529, 6733, 91417, 38672, 503, 1900, 584, 529, 336, 7910, 503, 88, 5418, 529, 74, 30596, 529, 2303, 38672, 83, 503, 1900, 82904] ...`
- tokens: `['ti', ' j', 'ök', 'ï', 't', ' j', 'ats', ' ja', ' m', 'ook', ' ti', ' ko', '’', 'oj', 'ï', 't', ' too', '’', 'pa', '’y', 'ï', ' j', 'ats', ' we', '’', 'em', 'ji', ' j', 'y', 'aa', '’', 'k', ' yo', '’', 'oy', 'ï', 't', ' j', 'ats', ' kop'] ...`
- decoded: `ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…`

**GPT-4o / GPT-5.x (o200k_base)** — 48 tokens, round-trip ✅
- ids: `[2832, 441, 28708, 117081, 441, 1838, 3165, 284, 762, 2919, 3194, 438, 6276, 117081, 3101, 438, 3899, 30980, 9954, 441, 1838, 581, 51084, 4133, 441, 14372, 438, 74, 7243, 438, 1107, 117081, 441, 1838, 21195, 74, 9954, 73, 95546, 45508] ...`
- tokens: `['ti', ' j', 'ök', 'ït', ' j', 'ats', ' ja', ' m', 'ook', ' ti', ' ko', '’', 'oj', 'ït', ' too', '’', 'pa', '’y', 'ï', ' j', 'ats', ' we', '’em', 'ji', ' j', 'yaa', '’', 'k', ' yo', '’', 'oy', 'ït', ' j', 'ats', ' kop', 'k', 'ï', 'j', 'xm', 'jy'] ...`
- decoded: `ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…`

**Gemma 4** — 51 tokens, round-trip ✅
- ids: `[3916, 673, 29724, 172234, 673, 2139, 4828, 520, 875, 3163, 6431, 236858, 4315, 172234, 2311, 236858, 4423, 236858, 236762, 238527, 673, 2139, 692, 236858, 581, 5573, 673, 231118, 236858, 236767, 12385, 236858, 1088, 172234, 673, 2139, 46826, 236767, 238527, 179915] ...`
- tokens: `['ti', '▁j', 'ök', 'ït', '▁j', 'ats', '▁ja', '▁m', 'ook', '▁ti', '▁ko', '’', 'oj', 'ït', '▁too', '’', 'pa', '’', 'y', 'ï', '▁j', 'ats', '▁we', '’', 'em', 'ji', '▁j', 'yaa', '’', 'k', '▁yo', '’', 'oy', 'ït', '▁j', 'ats', '▁kop', 'k', 'ï', 'jx'] ...`
- decoded: `ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…`

**Meta Muse Glimmer** — 49 tokens, round-trip ✅
- ids: `[2033, 493, 16656, 185950, 493, 2574, 4088, 2607, 599, 8209, 6205, 524, 5114, 185950, 5042, 524, 4467, 36219, 14323, 493, 2574, 675, 55097, 3600, 493, 3780, 77, 524, 87, 18686, 524, 1468, 185950, 493, 2574, 26237, 87, 14323, 147119, 58739] ...`
- tokens: `['ti', 'Ġj', 'Ã¶k', 'Ã¯t', 'Ġj', 'ats', 'Ġja', 'Ġmo', 'ok', 'Ġti', 'Ġko', 'âĢĻ', 'oj', 'Ã¯t', 'Ġtoo', 'âĢĻ', 'pa', 'âĢĻy', 'Ã¯', 'Ġj', 'ats', 'Ġwe', 'âĢĻem', 'ji', 'Ġj', 'ya', 'a', 'âĢĻ', 'k', 'Ġyo', 'âĢĻ', 'oy', 'Ã¯t', 'Ġj', 'ats', 'Ġkop', 'k', 'Ã¯', 'jx', 'mj'] ...`
- decoded: `ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…`

**Mistral Large 3** — 44 tokens, round-trip ❌
- ids: `[1116, 2043, 1246, 1107, 1239, 117041, 2476, 37968, 4046, 1116, 8003, 3659, 1239, 32059, 1484, 1417, 1239, 1106, 2476, 1808, 1356, 1106, 2043, 4263, 1489, 13504, 2340, 1239, 117041, 2476, 32487, 1107, 1239, 1106, 1120, 1109, 1106, 1121, 1228, 66163] ...`
- tokens: `['t', 'ij', 'ö', 'k', 'ï', 'tj', 'ats', 'jam', 'ook', 't', 'iko', 'oj', 'ï', 'tto', 'op', 'ay', 'ï', 'j', 'ats', 'we', 'em', 'j', 'ij', 'ya', 'ak', 'yo', 'oy', 'ï', 'tj', 'ats', 'kop', 'k', 'ï', 'j', 'x', 'm', 'j', 'y', 'ä', 'yat'] ...`
- decoded: `tijökïtjatsjamooktikoojïttoopayïjatsweemjijyaakyooyïtjatskopkïjxmjyäyat,weemji`

**Qwen3.8** — 53 tokens, round-trip ✅
- ids: `[9945, 492, 74166, 36328, 83, 492, 1798, 11598, 295, 1874, 8717, 14792, 515, 20612, 36328, 83, 2166, 515, 6387, 87210, 36328, 492, 1798, 567, 515, 334, 7508, 164712, 5137, 515, 74, 28534, 515, 2181, 36328, 83, 492, 1798, 78983, 74] ...`
- tokens: `['ti', 'Ġj', 'Ã¶k', 'Ã¯', 't', 'Ġj', 'ats', 'Ġja', 'Ġm', 'ook', 'Ġti', 'Ġko', 'âĢĻ', 'oj', 'Ã¯', 't', 'Ġtoo', 'âĢĻ', 'pa', 'âĢĻy', 'Ã¯', 'Ġj', 'ats', 'Ġwe', 'âĢĻ', 'em', 'ji', 'Ġjy', 'aa', 'âĢĻ', 'k', 'Ġyo', 'âĢĻ', 'oy', 'Ã¯', 't', 'Ġj', 'ats', 'Ġkop', 'k'] ...`
- decoded: `ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…`

**DeepSeek-V4-Flash** — 52 tokens, round-trip ✅
- ids: `[9417, 597, 41648, 122623, 597, 2760, 9739, 292, 854, 20608, 17465, 442, 9688, 122623, 2727, 442, 6256, 442, 91, 16709, 597, 2760, 579, 442, 381, 7063, 597, 4789, 67, 442, 77, 48748, 442, 1260, 122623, 597, 2760, 61573, 77, 16709] ...`
- tokens: `['ti', 'Ġj', 'Ã¶k', 'Ã¯t', 'Ġj', 'ats', 'Ġja', 'Ġm', 'ook', 'Ġti', 'Ġko', 'âĢĻ', 'oj', 'Ã¯t', 'Ġtoo', 'âĢĻ', 'pa', 'âĢĻ', 'y', 'Ã¯', 'Ġj', 'ats', 'Ġwe', 'âĢĻ', 'em', 'ji', 'Ġj', 'ya', 'a', 'âĢĻ', 'k', 'Ġyo', 'âĢĻ', 'oy', 'Ã¯t', 'Ġj', 'ats', 'Ġkop', 'k', 'Ã¯'] ...`
- decoded: `ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…`

**GLM-5.2** — 55 tokens, round-trip ✅
- ids: `[10246, 502, 76182, 37377, 83, 502, 1862, 11931, 296, 1941, 8985, 15224, 527, 21217, 37377, 83, 2238, 527, 6595, 89571, 37377, 502, 1862, 582, 527, 336, 7754, 502, 88, 5305, 527, 74, 29385, 527, 2253, 37377, 83, 502, 1862, 81136] ...`
- tokens: `['ti', 'Ġj', 'Ã¶k', 'Ã¯', 't', 'Ġj', 'ats', 'Ġja', 'Ġm', 'ook', 'Ġti', 'Ġko', 'âĢĻ', 'oj', 'Ã¯', 't', 'Ġtoo', 'âĢĻ', 'pa', 'âĢĻy', 'Ã¯', 'Ġj', 'ats', 'Ġwe', 'âĢĻ', 'em', 'ji', 'Ġj', 'y', 'aa', 'âĢĻ', 'k', 'Ġyo', 'âĢĻ', 'oy', 'Ã¯', 't', 'Ġj', 'ats', 'Ġkop'] ...`
- decoded: `ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…`

**Kimi K2.6** — 56 tokens, round-trip ✅
- ids: `[14098, 712, 87966, 44187, 83, 712, 2632, 17001, 300, 906, 24468, 26885, 553, 6386, 44187, 83, 3143, 553, 10679, 553, 88, 44187, 712, 2632, 645, 553, 426, 15799, 712, 88, 7028, 553, 74, 35064, 553, 1511, 44187, 83, 712, 2632] ...`
- tokens: `['ti', 'Ġj', 'Ã¶k', 'Ã¯', 't', 'Ġj', 'ats', 'Ġja', 'Ġm', 'ook', 'Ġti', 'Ġko', 'âĢĻ', 'oj', 'Ã¯', 't', 'Ġtoo', 'âĢĻ', 'pa', 'âĢĻ', 'y', 'Ã¯', 'Ġj', 'ats', 'Ġwe', 'âĢĻ', 'em', 'ji', 'Ġj', 'y', 'aa', 'âĢĻ', 'k', 'Ġyo', 'âĢĻ', 'oy', 'Ã¯', 't', 'Ġj', 'ats'] ...`
- decoded: `ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…`

**NLLB-200** — 52 tokens, round-trip ❌
- ids: `[206, 61, 4279, 12289, 61, 1092, 423, 316, 91, 206, 262, 3, 3031, 12289, 8872, 3, 273, 3, 248078, 248654, 61, 1092, 659, 3, 64, 320, 61, 6161, 3, 248071, 533, 3, 7517, 12289, 61, 1092, 4073, 248071, 248654, 248086] ...`
- tokens: `['▁ti', '▁j', 'ök', 'ït', '▁j', 'ats', '▁ja', '▁mo', 'ok', '▁ti', '▁ko', '<unk>', 'oj', 'ït', '▁too', '<unk>', 'pa', '<unk>', 'y', 'ï', '▁j', 'ats', '▁we', '<unk>', 'em', 'ji', '▁j', 'yaa', '<unk>', 'k', '▁yo', '<unk>', 'oy', 'ït', '▁j', 'ats', '▁kop', 'k', 'ï', 'j'] ...`
- decoded: `ti jökït jats ja mook ti ko<unk>ojït too<unk>pa<unk>yï jats we<unk>emji jyaa<unk>k yo<unk>oyït jats …`

**ByT5 (pure byte-level)** — 126 tokens, round-trip ✅
- ids: `[119, 108, 35, 109, 198, 185, 110, 198, 178, 119, 35, 109, 100, 119, 118, 35, 109, 100, 35, 112, 114, 114, 110, 35, 119, 108, 35, 110, 114, 229, 131, 156, 114, 109, 198, 178, 119, 35, 119, 114] ...`
- tokens: `['t', 'i', ' ', 'j', 'Ã', '¶', 'k', 'Ã', '¯', 't', ' ', 'j', 'a', 't', 's', ' ', 'j', 'a', ' ', 'm', 'o', 'o', 'k', ' ', 't', 'i', ' ', 'k', 'o', 'â', '\x80', '\x99', 'o', 'j', 'Ã', '¯', 't', ' ', 't', 'o'] ...`
- decoded: `ti jökït jats ja mook ti ko’ojït too’pa’yï jats we’emji jyaa’k yo’oyït jats kopkïjxmjyä’yat, we’emji…`

---
### mxp — Ayuujk

**Source text (first 100 chars):**
> Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…

**Tachiwin (ours)** — 51 tokens, round-trip ✅
- ids: `[4222, 735, 4653, 2258, 639, 2778, 3500, 12689, 956, 11638, 327, 18694, 18694, 323, 337, 324, 41010, 329, 324, 336, 1581, 329, 56783, 2285, 7005, 1365, 956, 810, 1022, 19614, 866, 7616, 7618, 6348, 62333, 356, 2098, 707, 4015, 679] ...`
- tokens: `['Ti', 'ik', 'Ã«j', 'xp', 'Ġk', 'uts', "Ã«'", 'Ã«k', 'Ã¯', 'ĠkuĠ', 'N', 'ÃĦ', 'ÃĦ', 'J', 'X', 'K', 'OJ', 'P', 'K', 'W', 'EN', 'P', 'Ġnts', 'Ã«n', 'Ã¤Ã¤', "'y", 'Ã¯', 'nt', 'ĠT', 'iiĠn', 'tu', "u'n", 'Ã¯n', 'pĠj', 'Ã¯tsĠ', 'k', "a'Ġn", 'ku', 'mÃ¤', 'Ã¤'] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

**GPT-2** — 71 tokens, round-trip ✅
- ids: `[40533, 1134, 26689, 73, 42372, 479, 5500, 26689, 6, 26689, 74, 26884, 479, 84, 399, 127, 226, 127, 226, 41, 55, 22328, 12889, 42, 54, 1677, 47, 299, 912, 26689, 77, 11033, 11033, 6, 88, 26884, 429, 309, 4178, 299] ...`
- tokens: `['Ti', 'ik', 'Ã«', 'j', 'xp', 'Ġk', 'uts', 'Ã«', "'", 'Ã«', 'k', 'Ã¯', 'Ġk', 'u', 'ĠN', 'Ã', 'Ħ', 'Ã', 'Ħ', 'J', 'X', 'KO', 'JP', 'K', 'W', 'EN', 'P', 'Ġn', 'ts', 'Ã«', 'n', 'Ã¤', 'Ã¤', "'", 'y', 'Ã¯', 'nt', 'ĠT', 'ii', 'Ġn'] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 59 tokens, round-trip ✅
- ids: `[46451, 1609, 12456, 73, 36825, 597, 6256, 12456, 6, 12456, 74, 38672, 37700, 452, 88075, 88075, 41, 55, 56047, 41, 23037, 54, 965, 47, 308, 2641, 88655, 43543, 59858, 38672, 406, 350, 3893, 308, 25506, 84, 44886, 38672, 6331, 503] ...`
- tokens: `['Ti', 'ik', 'ë', 'j', 'xp', ' k', 'uts', 'ë', "'", 'ë', 'k', 'ï', ' ku', ' N', 'Ä', 'Ä', 'J', 'X', 'KO', 'J', 'PK', 'W', 'EN', 'P', ' n', 'ts', 'ën', 'ää', "'y", 'ï', 'nt', ' T', 'ii', ' n', 'tu', 'u', "'n", 'ï', 'np', ' j'] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

**GPT-4o / GPT-5.x (o200k_base)** — 55 tokens, round-trip ✅
- ids: `[39091, 507, 1730, 73, 65620, 63101, 1730, 6, 1730, 74, 9954, 2556, 478, 12921, 12921, 41, 55, 50294, 41, 24568, 54, 1262, 47, 38583, 13371, 8705, 27913, 9954, 578, 353, 3573, 7646, 9084, 15245, 9954, 12766, 441, 9954, 1561, 1908] ...`
- tokens: `['Ti', 'ik', 'ë', 'j', 'xp', ' kuts', 'ë', "'", 'ë', 'k', 'ï', ' ku', ' N', 'Ä', 'Ä', 'J', 'X', 'KO', 'J', 'PK', 'W', 'EN', 'P', ' nts', 'ën', 'ää', "'y", 'ï', 'nt', ' T', 'ii', ' nt', 'uu', "'n", 'ï', 'np', ' j', 'ï', 'ts', ' ka'] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

**Gemma 4** — 58 tokens, round-trip ✅
- ids: `[30284, 727, 237542, 236804, 66608, 189904, 237542, 236789, 237542, 236767, 238527, 10115, 646, 239122, 239122, 236292, 31823, 25086, 85703, 1439, 236791, 538, 1412, 40933, 16768, 236789, 236762, 238527, 666, 558, 3436, 538, 11372, 236756, 236789, 236749, 238527, 8435, 673, 238527] ...`
- tokens: `['Ti', 'ik', 'ë', 'j', 'xp', '▁kuts', 'ë', "'", 'ë', 'k', 'ï', '▁ku', '▁N', 'Ä', 'Ä', 'JX', 'KO', 'JP', 'KW', 'EN', 'P', '▁n', 'ts', 'ën', 'ää', "'", 'y', 'ï', 'nt', '▁T', 'ii', '▁n', 'tu', 'u', "'", 'n', 'ï', 'np', '▁j', 'ï'] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

**Meta Muse Glimmer** — 55 tokens, round-trip ✅
- ids: `[41631, 558, 1207, 86, 52683, 110781, 1207, 19, 1207, 87, 14323, 9170, 448, 130982, 54, 68, 55278, 54, 20802, 67, 1183, 60, 134077, 13643, 11655, 30959, 14323, 4923, 350, 2778, 307, 9607, 97, 18745, 14323, 12351, 493, 14323, 1420, 5233] ...`
- tokens: `['Ti', 'ik', 'Ã«', 'j', 'xp', 'Ġkuts', 'Ã«', "'", 'Ã«', 'k', 'Ã¯', 'Ġku', 'ĠN', 'ÃĦÃĦ', 'J', 'X', 'KO', 'J', 'PK', 'W', 'EN', 'P', 'Ġnts', 'Ã«n', 'Ã¤Ã¤', "'y", 'Ã¯', 'nt', 'ĠT', 'ii', 'Ġn', 'tu', 'u', "'n", 'Ã¯', 'np', 'Ġj', 'Ã¯', 'ts', 'Ġka'] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

**Mistral Large 3** — 58 tokens, round-trip ❌
- ids: `[41491, 1552, 1235, 1106, 1120, 64312, 14694, 1235, 1039, 1235, 1107, 1239, 4106, 1078, 1196, 1196, 1074, 1088, 44338, 1074, 47053, 1087, 4456, 1080, 1684, 1115, 1235, 1110, 1228, 1228, 21790, 1239, 1684, 41491, 1594, 47583, 14362, 1239, 20994, 1106] ...`
- tokens: `['Ti', 'ik', 'ë', 'j', 'x', 'pk', 'uts', 'ë', "'", 'ë', 'k', 'ï', 'ku', 'N', 'Ä', 'Ä', 'J', 'X', 'KO', 'J', 'PK', 'W', 'EN', 'P', 'nt', 's', 'ë', 'n', 'ä', 'ä', "'y", 'ï', 'nt', 'Ti', 'int', 'uu', "'n", 'ï', 'np', 'j'] ...`
- decoded: `Tiikëjxpkutsë'ëkïkuNÄÄJXKOJPKWENPntsënää'yïntTiintuu'nïnpjïtska'nkumää'yïntkujanääjxjya`

**Qwen3.8** — 58 tokens, round-trip ✅
- ids: `[43838, 1524, 11831, 73, 34541, 580, 5936, 11831, 6, 11831, 74, 36328, 35390, 443, 83975, 83975, 41, 55, 53100, 41, 21553, 54, 923, 47, 307, 2491, 84538, 41033, 56771, 36328, 398, 345, 3680, 307, 198135, 42336, 36328, 6006, 492, 36328] ...`
- tokens: `['Ti', 'ik', 'Ã«', 'j', 'xp', 'Ġk', 'uts', 'Ã«', "'", 'Ã«', 'k', 'Ã¯', 'Ġku', 'ĠN', 'ÃĦ', 'ÃĦ', 'J', 'X', 'KO', 'J', 'PK', 'W', 'EN', 'P', 'Ġn', 'ts', 'Ã«n', 'Ã¤Ã¤', "'y", 'Ã¯', 'nt', 'ĠT', 'ii', 'Ġn', 'tuu', "'n", 'Ã¯', 'np', 'Ġj', 'Ã¯'] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

**DeepSeek-V4-Flash** — 58 tokens, round-trip ✅
- ids: `[38556, 635, 11241, 76, 66562, 473, 12027, 11241, 9, 11241, 77, 16709, 25079, 471, 38857, 38857, 44, 58, 49100, 31172, 69495, 2389, 50, 313, 1648, 55299, 24941, 71067, 16709, 533, 330, 4268, 313, 19679, 87, 55592, 16709, 31447, 597, 16709] ...`
- tokens: `['Ti', 'ik', 'Ã«', 'j', 'xp', 'Ġk', 'uts', 'Ã«', "'", 'Ã«', 'k', 'Ã¯', 'Ġku', 'ĠN', 'ÃĦ', 'ÃĦ', 'J', 'X', 'KO', 'JP', 'KW', 'EN', 'P', 'Ġn', 'ts', 'Ã«n', 'Ã¤Ã¤', "'y", 'Ã¯', 'nt', 'ĠT', 'ii', 'Ġn', 'tu', 'u', "'n", 'Ã¯', 'np', 'Ġj', 'Ã¯'] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

**GLM-5.2** — 58 tokens, round-trip ✅
- ids: `[45083, 1579, 12173, 73, 35547, 595, 6128, 12173, 6, 12173, 74, 37377, 36412, 451, 86255, 86255, 41, 55, 54578, 41, 22186, 54, 953, 47, 308, 2576, 86829, 42200, 58353, 37377, 406, 350, 3808, 308, 143830, 43536, 37377, 6199, 502, 37377] ...`
- tokens: `['Ti', 'ik', 'Ã«', 'j', 'xp', 'Ġk', 'uts', 'Ã«', "'", 'Ã«', 'k', 'Ã¯', 'Ġku', 'ĠN', 'ÃĦ', 'ÃĦ', 'J', 'X', 'KO', 'J', 'PK', 'W', 'EN', 'P', 'Ġn', 'ts', 'Ã«n', 'Ã¤Ã¤', "'y", 'Ã¯', 'nt', 'ĠT', 'ii', 'Ġn', 'tuu', "'n", 'Ã¯', 'np', 'Ġj', 'Ã¯'] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

**Kimi K2.6** — 57 tokens, round-trip ✅
- ids: `[72366, 2046, 7863, 73, 36673, 718, 12291, 7863, 6, 7863, 74, 44187, 33843, 575, 142810, 142810, 101946, 65491, 41, 20007, 54, 1254, 47, 326, 1891, 64158, 44561, 117657, 44187, 490, 377, 6538, 326, 32610, 84, 57055, 44187, 13203, 712, 44187] ...`
- tokens: `['Ti', 'ik', 'Ã«', 'j', 'xp', 'Ġk', 'uts', 'Ã«', "'", 'Ã«', 'k', 'Ã¯', 'Ġku', 'ĠN', 'ÃĦ', 'ÃĦ', 'JX', 'KO', 'J', 'PK', 'W', 'EN', 'P', 'Ġn', 'ts', 'Ã«n', 'Ã¤Ã¤', "'y", 'Ã¯', 'nt', 'ĠT', 'ii', 'Ġn', 'tu', 'u', "'n", 'Ã¯', 'np', 'Ġj', 'Ã¯'] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

**NLLB-200** — 56 tokens, round-trip ❌
- ids: `[2230, 45858, 248086, 248153, 248077, 15073, 248170, 248116, 44627, 248654, 90, 84, 249932, 249932, 248194, 248747, 75838, 172276, 248152, 248254, 7838, 248167, 7734, 1614, 1845, 248116, 248078, 248654, 3745, 163183, 5, 20518, 248116, 248063, 5683, 248077, 61, 212932, 99, 248116] ...`
- tokens: `['▁Ti', 'ikë', 'j', 'x', 'p', '▁kuts', 'ë', "'", 'ëk', 'ï', '▁ku', '▁N', 'Ä', 'Ä', 'J', 'X', 'KO', 'JP', 'K', 'W', 'EN', 'P', '▁nts', 'ën', 'ää', "'", 'y', 'ï', 'nt', '▁Tii', '▁n', 'tuu', "'", 'n', 'ïn', 'p', '▁j', 'ïts', '▁ka', "'"] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

**ByT5 (pure byte-level)** — 120 tokens, round-trip ✅
- ids: `[87, 108, 108, 110, 198, 174, 109, 123, 115, 35, 110, 120, 119, 118, 198, 174, 42, 198, 174, 110, 198, 178, 35, 110, 120, 35, 81, 198, 135, 198, 135, 77, 91, 78, 82, 77, 83, 78, 90, 72] ...`
- tokens: `['T', 'i', 'i', 'k', 'Ã', '«', 'j', 'x', 'p', ' ', 'k', 'u', 't', 's', 'Ã', '«', "'", 'Ã', '«', 'k', 'Ã', '¯', ' ', 'k', 'u', ' ', 'N', 'Ã', '\x84', 'Ã', '\x84', 'J', 'X', 'K', 'O', 'J', 'P', 'K', 'W', 'E'] ...`
- decoded: `Tiikëjxp kutsë'ëkï ku NÄÄJXKOJPKWENP ntsënää'yïnt Tii ntuu'nïnp jïts ka' nkumää'yïnt ku ja nääjx jya…`

---
### mxq — Ayuk

**Source text (first 100 chars):**
> Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…

**Tachiwin (ours)** — 42 tokens, round-trip ✅
- ids: `[326, 9159, 18477, 938, 18670, 15025, 983, 9159, 31062, 15839, 653, 8087, 624, 34097, 691, 13151, 15025, 609, 9159, 18477, 938, 18670, 15025, 653, 8087, 1799, 3258, 983, 9159, 31062, 956, 6348, 549, 23710, 978, 361, 4779, 8087, 624, 959] ...`
- tokens: `['M', 'Ã¯j', 'aâĢĻy', 'ty', 'Ã¯jk', 'Ã¯ch', 'ĠÃ±', 'Ã¯j', 'aâĢĻty', 'Ã¯p', 'Ġx', 'Ã¯Ã¯', 'Ġp', 'oâĢĻoĠ', 'Di', 'âĢĻib', 'Ã¯ch', 'Ġm', 'Ã¯j', 'aâĢĻy', 'ty', 'Ã¯jk', 'Ã¯ch', 'Ġx', 'Ã¯Ã¯', 'may', 'typ', 'ĠÃ±', 'Ã¯j', 'aâĢĻty', 'Ã¯', 'pĠj', 'an', 'aâĢĻaĠ', 'oy', 'p', 'yĠx', 'Ã¯Ã¯', 'Ġp', 'oâĢĻ'] ...`
- decoded: `Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…`

**GPT-2** — 77 tokens, round-trip ✅
- ids: `[44, 26884, 6592, 447, 247, 88, 774, 26884, 73, 74, 26884, 354, 6184, 109, 26884, 6592, 447, 247, 774, 26884, 79, 2124, 26884, 26884, 745, 447, 247, 78, 6031, 447, 247, 571, 26884, 354, 285, 26884, 6592, 447, 247, 88] ...`
- tokens: `['M', 'Ã¯', 'ja', 'âĢ', 'Ļ', 'y', 'ty', 'Ã¯', 'j', 'k', 'Ã¯', 'ch', 'ĠÃ', '±', 'Ã¯', 'ja', 'âĢ', 'Ļ', 'ty', 'Ã¯', 'p', 'Ġx', 'Ã¯', 'Ã¯', 'Ġpo', 'âĢ', 'Ļ', 'o', 'ĠDi', 'âĢ', 'Ļ', 'ib', 'Ã¯', 'ch', 'Ġm', 'Ã¯', 'ja', 'âĢ', 'Ļ', 'y'] ...`
- decoded: `Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 63 tokens, round-trip ✅
- ids: `[44, 38672, 5697, 91417, 1919, 38672, 42908, 38672, 331, 1717, 109, 38672, 5697, 1431, 88, 38672, 79, 865, 38672, 38672, 3273, 529, 78, 7923, 529, 581, 38672, 331, 296, 38672, 5697, 91417, 1919, 38672, 42908, 38672, 331, 865, 38672, 38672] ...`
- tokens: `['M', 'ï', 'ja', '’y', 'ty', 'ï', 'jk', 'ï', 'ch', ' �', '�', 'ï', 'ja', '’t', 'y', 'ï', 'p', ' x', 'ï', 'ï', ' po', '’', 'o', ' Di', '’', 'ib', 'ï', 'ch', ' m', 'ï', 'ja', '’y', 'ty', 'ï', 'jk', 'ï', 'ch', ' x', 'ï', 'ï'] ...`
- decoded: `Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…`

**GPT-4o / GPT-5.x (o200k_base)** — 57 tokens, round-trip ✅
- ids: `[44, 9954, 2067, 30980, 1206, 9954, 88082, 9954, 332, 47973, 9954, 2067, 438, 1206, 9954, 79, 1215, 9954, 9954, 2482, 54749, 9196, 57935, 9954, 332, 284, 9954, 2067, 30980, 1206, 9954, 88082, 9954, 332, 1215, 9954, 9954, 21065, 5619, 47973] ...`
- tokens: `['M', 'ï', 'ja', '’y', 'ty', 'ï', 'jk', 'ï', 'ch', ' ñ', 'ï', 'ja', '’', 'ty', 'ï', 'p', ' x', 'ï', 'ï', ' po', '’o', ' Di', '’ib', 'ï', 'ch', ' m', 'ï', 'ja', '’y', 'ty', 'ï', 'jk', 'ï', 'ch', ' x', 'ï', 'ï', 'may', 'typ', ' ñ'] ...`
- decoded: `Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…`

**Gemma 4** — 62 tokens, round-trip ✅
- ids: `[236792, 238527, 2489, 236858, 112793, 238527, 42838, 238527, 574, 131079, 238527, 2489, 236858, 1363, 238527, 236758, 1123, 238527, 238527, 2099, 236858, 236748, 6085, 236858, 748, 238527, 574, 520, 238527, 2489, 236858, 112793, 238527, 42838, 238527, 574, 1123, 238527, 238527, 14786] ...`
- tokens: `['M', 'ï', 'ja', '’', 'yty', 'ï', 'jk', 'ï', 'ch', '▁ñ', 'ï', 'ja', '’', 'ty', 'ï', 'p', '▁x', 'ï', 'ï', '▁po', '’', 'o', '▁Di', '’', 'ib', 'ï', 'ch', '▁m', 'ï', 'ja', '’', 'yty', 'ï', 'jk', 'ï', 'ch', '▁x', 'ï', 'ï', 'may'] ...`
- decoded: `Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…`

**Meta Muse Glimmer** — 59 tokens, round-trip ✅
- ids: `[57, 14323, 2085, 36219, 1178, 14323, 56949, 14323, 334, 131440, 14323, 2085, 524, 1178, 14323, 92, 831, 14323, 14323, 1791, 69985, 7027, 524, 609, 14323, 334, 287, 14323, 2085, 36219, 1178, 14323, 56949, 14323, 334, 831, 14323, 14323, 16358, 6325] ...`
- tokens: `['M', 'Ã¯', 'ja', 'âĢĻy', 'ty', 'Ã¯', 'jk', 'Ã¯', 'ch', 'ĠÃ±', 'Ã¯', 'ja', 'âĢĻ', 'ty', 'Ã¯', 'p', 'Ġx', 'Ã¯', 'Ã¯', 'Ġpo', 'âĢĻo', 'ĠDi', 'âĢĻ', 'ib', 'Ã¯', 'ch', 'Ġm', 'Ã¯', 'ja', 'âĢĻy', 'ty', 'Ã¯', 'jk', 'Ã¯', 'ch', 'Ġx', 'Ã¯', 'Ã¯', 'may', 'typ'] ...`
- decoded: `Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…`

**Mistral Large 3** — 52 tokens, round-trip ❌
- ids: `[1077, 1239, 1106, 1417, 2760, 1239, 77529, 1239, 1331, 1241, 1239, 33359, 1121, 1239, 3654, 1239, 1239, 2531, 1111, 20609, 1612, 1239, 1331, 1109, 1239, 1106, 1417, 2760, 1239, 77529, 1239, 1331, 1120, 1239, 1239, 22599, 15597, 1241, 1239, 33359] ...`
- tokens: `['M', 'ï', 'j', 'ay', 'ty', 'ï', 'jk', 'ï', 'ch', 'ñ', 'ï', 'jat', 'y', 'ï', 'px', 'ï', 'ï', 'po', 'o', 'Di', 'ib', 'ï', 'ch', 'm', 'ï', 'j', 'ay', 'ty', 'ï', 'jk', 'ï', 'ch', 'x', 'ï', 'ï', 'may', 'typ', 'ñ', 'ï', 'jat'] ...`
- decoded: `MïjaytyïjkïchñïjatyïpxïïpooDiibïchmïjaytyïjkïchxïïmaytypñïjatyïpjanaaoypyxïïpoom`

**Qwen3.8** — 63 tokens, round-trip ✅
- ids: `[44, 36328, 5405, 87210, 1816, 36328, 40429, 36328, 329, 1624, 109, 36328, 5405, 1357, 88, 36328, 79, 830, 36328, 36328, 3091, 515, 78, 7521, 515, 564, 36328, 329, 295, 36328, 5405, 87210, 1816, 36328, 40429, 36328, 329, 830, 36328, 36328] ...`
- tokens: `['M', 'Ã¯', 'ja', 'âĢĻy', 'ty', 'Ã¯', 'jk', 'Ã¯', 'ch', 'ĠÃ', '±', 'Ã¯', 'ja', 'âĢĻt', 'y', 'Ã¯', 'p', 'Ġx', 'Ã¯', 'Ã¯', 'Ġpo', 'âĢĻ', 'o', 'ĠDi', 'âĢĻ', 'ib', 'Ã¯', 'ch', 'Ġm', 'Ã¯', 'ja', 'âĢĻy', 'ty', 'Ã¯', 'jk', 'Ã¯', 'ch', 'Ġx', 'Ã¯', 'Ã¯'] ...`
- decoded: `Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…`

**DeepSeek-V4-Flash** — 65 tokens, round-trip ✅
- ids: `[47, 16709, 5154, 442, 91, 1189, 16709, 46510, 16709, 348, 110007, 16709, 5154, 442, 1189, 16709, 82, 1527, 16709, 16709, 1159, 442, 81, 6625, 442, 686, 16709, 348, 292, 16709, 5154, 442, 91, 1189, 16709, 46510, 16709, 348, 1527, 16709] ...`
- tokens: `['M', 'Ã¯', 'ja', 'âĢĻ', 'y', 'ty', 'Ã¯', 'jk', 'Ã¯', 'ch', 'ĠÃ±', 'Ã¯', 'ja', 'âĢĻ', 'ty', 'Ã¯', 'p', 'Ġx', 'Ã¯', 'Ã¯', 'Ġpo', 'âĢĻ', 'o', 'ĠDi', 'âĢĻ', 'ib', 'Ã¯', 'ch', 'Ġm', 'Ã¯', 'ja', 'âĢĻ', 'y', 'ty', 'Ã¯', 'jk', 'Ã¯', 'ch', 'Ġx', 'Ã¯'] ...`
- decoded: `Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…`

**GLM-5.2** — 63 tokens, round-trip ✅
- ids: `[44, 37377, 5580, 89571, 1881, 37377, 41572, 37377, 331, 1683, 109, 37377, 5580, 1405, 88, 37377, 79, 856, 37377, 37377, 3193, 527, 78, 7767, 527, 579, 37377, 331, 296, 37377, 5580, 89571, 1881, 37377, 41572, 37377, 331, 856, 37377, 37377] ...`
- tokens: `['M', 'Ã¯', 'ja', 'âĢĻy', 'ty', 'Ã¯', 'jk', 'Ã¯', 'ch', 'ĠÃ', '±', 'Ã¯', 'ja', 'âĢĻt', 'y', 'Ã¯', 'p', 'Ġx', 'Ã¯', 'Ã¯', 'Ġpo', 'âĢĻ', 'o', 'ĠDi', 'âĢĻ', 'ib', 'Ã¯', 'ch', 'Ġm', 'Ã¯', 'ja', 'âĢĻy', 'ty', 'Ã¯', 'jk', 'Ã¯', 'ch', 'Ġx', 'Ã¯', 'Ã¯'] ...`
- decoded: `Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…`

**Kimi K2.6** — 66 tokens, round-trip ✅
- ids: `[44, 44187, 8647, 553, 88, 1276, 44187, 48428, 44187, 409, 3648, 109, 44187, 8647, 553, 1276, 44187, 79, 1288, 44187, 44187, 8061, 553, 78, 13586, 553, 782, 44187, 409, 300, 44187, 8647, 553, 88, 1276, 44187, 48428, 44187, 409, 1288] ...`
- tokens: `['M', 'Ã¯', 'ja', 'âĢĻ', 'y', 'ty', 'Ã¯', 'jk', 'Ã¯', 'ch', 'ĠÃ', '±', 'Ã¯', 'ja', 'âĢĻ', 'ty', 'Ã¯', 'p', 'Ġx', 'Ã¯', 'Ã¯', 'Ġpo', 'âĢĻ', 'o', 'ĠDi', 'âĢĻ', 'ib', 'Ã¯', 'ch', 'Ġm', 'Ã¯', 'ja', 'âĢĻ', 'y', 'ty', 'Ã¯', 'jk', 'Ã¯', 'ch', 'Ġx'] ...`
- decoded: `Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…`

**NLLB-200** — 55 tokens, round-trip ❌
- ids: `[72, 248654, 197, 3, 22287, 248654, 17656, 248654, 65, 2407, 248654, 197, 3, 5908, 78063, 397, 22607, 390, 3, 248064, 1041, 3, 421, 248654, 65, 64144, 197, 3, 22287, 248654, 17656, 248654, 65, 397, 22607, 6470, 240408, 2407, 248654, 197] ...`
- tokens: `['▁M', 'ï', 'ja', '<unk>', 'yty', 'ï', 'jk', 'ï', 'ch', '▁ñ', 'ï', 'ja', '<unk>', 'ty', 'ïp', '▁x', 'ïï', '▁po', '<unk>', 'o', '▁Di', '<unk>', 'ib', 'ï', 'ch', '▁mï', 'ja', '<unk>', 'yty', 'ï', 'jk', 'ï', 'ch', '▁x', 'ïï', 'may', 'typ', '▁ñ', 'ï', 'ja'] ...`
- decoded: `Mïja<unk>ytyïjkïch ñïja<unk>tyïp xïï po<unk>o Di<unk>ibïch mïja<unk>ytyïjkïch xïïmaytyp ñïja<unk>tyï…`

**ByT5 (pure byte-level)** — 138 tokens, round-trip ✅
- ids: `[80, 198, 178, 109, 100, 229, 131, 156, 124, 119, 124, 198, 178, 109, 110, 198, 178, 102, 107, 35, 198, 180, 198, 178, 109, 100, 229, 131, 156, 119, 124, 198, 178, 115, 35, 123, 198, 178, 198, 178] ...`
- tokens: `['M', 'Ã', '¯', 'j', 'a', 'â', '\x80', '\x99', 'y', 't', 'y', 'Ã', '¯', 'j', 'k', 'Ã', '¯', 'c', 'h', ' ', 'Ã', '±', 'Ã', '¯', 'j', 'a', 'â', '\x80', '\x99', 't', 'y', 'Ã', '¯', 'p', ' ', 'x', 'Ã', '¯', 'Ã', '¯'] ...`
- decoded: `Mïja’ytyïjkïch ñïja’tyïp xïï po’o Di’ibïch mïja’ytyïjkïch xïïmaytyp ñïja’tyïp jana’a oypy xïï po’o m…`

---
### xta — Tu̱'un sâvi

**Source text (first 100 chars):**
> tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …

**Tachiwin (ours)** — 26 tokens, round-trip ✅
- ids: `[696, 47230, 1243, 370, 1880, 1019, 571, 1150, 1019, 56880, 2292, 1588, 1019, 31855, 39176, 14984, 13981, 795, 2153, 13912, 18085, 10896, 11860, 30255, 2453, 1506]`
- tokens: `['ts', 'otsil', 'ĠI', 'y', 'oĠch', 'aĠcu', 'it', 'iĠch', 'aĠcu', 'aĠcatiĠtuhunĠ', 'âĢ¢', 'Cu', 'aĠcu', 'hinĠn', 'uĠcat', 'iĠtuhunĠ', 'tiÃ±', 'uĠn', 'uĠcu', 'uĠchiĠ', '-S', 'aludĠ', 'vah', 'aĠtiÃ±', 'u,Ġ', 'âĢ¦']`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

**GPT-2** — 46 tokens, round-trip ✅
- ids: `[912, 1747, 346, 314, 8226, 17792, 269, 5013, 72, 17792, 269, 6413, 3797, 72, 256, 7456, 403, 5595, 34, 6413, 269, 7456, 259, 14364, 3797, 72, 256, 7456, 403, 46668, 12654, 84, 14364, 269, 12303, 33166, 532, 19221, 463, 410] ...`
- tokens: `['ts', 'ots', 'il', 'ĠI', 'yo', 'Ġcha', 'Ġc', 'uit', 'i', 'Ġcha', 'Ġc', 'ua', 'Ġcat', 'i', 'Ġt', 'uh', 'un', 'ĠâĢ¢', 'C', 'ua', 'Ġc', 'uh', 'in', 'Ġnu', 'Ġcat', 'i', 'Ġt', 'uh', 'un', 'Ġti', 'Ã±', 'u', 'Ġnu', 'Ġc', 'uu', 'Ġchi', 'Ġ-', 'Sal', 'ud', 'Ġv'] ...`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 45 tokens, round-trip ✅
- ids: `[2641, 2469, 321, 358, 16417, 13826, 272, 3159, 72, 13826, 272, 4381, 8415, 72, 9964, 71, 359, 7436, 34, 4381, 7015, 42657, 11148, 8415, 72, 9964, 71, 359, 9165, 5771, 84, 11148, 7015, 84, 26883, 482, 17691, 664, 348, 13856] ...`
- tokens: `['ts', 'ots', 'il', ' I', 'yo', ' cha', ' c', 'uit', 'i', ' cha', ' c', 'ua', ' cat', 'i', ' tu', 'h', 'un', ' •', 'C', 'ua', ' cu', 'hin', ' nu', ' cat', 'i', ' tu', 'h', 'un', ' ti', 'ñ', 'u', ' nu', ' cu', 'u', ' chi', ' -', 'Sal', 'ud', ' v', 'aha'] ...`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

**GPT-4o / GPT-5.x (o200k_base)** — 41 tokens, round-trip ✅
- ids: `[1561, 2677, 311, 90792, 7884, 274, 2136, 72, 7884, 132906, 274, 3009, 3334, 55760, 7657, 34, 2425, 2862, 15050, 4120, 274, 3009, 3334, 55760, 2919, 1871, 84, 4120, 2862, 84, 13069, 533, 15865, 527, 323, 5412, 2919, 1871, 84, 11] ...`
- tokens: `['ts', 'ots', 'il', ' Iyo', ' cha', ' c', 'uit', 'i', ' cha', ' cua', ' c', 'ati', ' tu', 'hun', ' •', 'C', 'ua', ' cu', 'hin', ' nu', ' c', 'ati', ' tu', 'hun', ' ti', 'ñ', 'u', ' nu', ' cu', 'u', ' chi', ' -', 'Sal', 'ud', ' v', 'aha', ' ti', 'ñ', 'u', ','] ...`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

**Gemma 4** — 39 tokens, round-trip ✅
- ids: `[1412, 1498, 543, 564, 9671, 8700, 2757, 4037, 8700, 135037, 118970, 88689, 602, 4924, 236780, 3271, 2757, 25550, 6713, 118970, 88689, 602, 3163, 237168, 236756, 6713, 2757, 236756, 8665, 753, 14319, 689, 566, 8377, 3163, 237168, 236756, 236764, 7881]`
- tokens: `['ts', 'ots', 'il', '▁I', 'yo', '▁cha', '▁cu', 'iti', '▁cha', '▁cua', '▁cati', '▁tuh', 'un', '▁•', 'C', 'ua', '▁cu', 'hin', '▁nu', '▁cati', '▁tuh', 'un', '▁ti', 'ñ', 'u', '▁nu', '▁cu', 'u', '▁chi', '▁-', 'Sal', 'ud', '▁v', 'aha', '▁ti', 'ñ', 'u', ',', '▁…']`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

**Meta Muse Glimmer** — 41 tokens, round-trip ✅
- ids: `[1420, 3347, 320, 372, 13021, 11192, 2312, 4674, 11192, 141136, 271, 3426, 4370, 107721, 4754, 47, 2563, 2312, 19342, 3884, 271, 3426, 4370, 107721, 8209, 2261, 97, 3884, 2312, 97, 9552, 430, 20795, 582, 326, 8590, 8209, 2261, 97, 24] ...`
- tokens: `['ts', 'ots', 'il', 'ĠI', 'yo', 'Ġcha', 'Ġcu', 'iti', 'Ġcha', 'Ġcua', 'Ġc', 'ati', 'Ġtu', 'hun', 'ĠâĢ¢', 'C', 'ua', 'Ġcu', 'hin', 'Ġnu', 'Ġc', 'ati', 'Ġtu', 'hun', 'Ġti', 'Ã±', 'u', 'Ġnu', 'Ġcu', 'u', 'Ġchi', 'Ġ-', 'Sal', 'ud', 'Ġv', 'aha', 'Ġti', 'Ã±', 'u', ','] ...`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

**Mistral Large 3** — 36 tokens, round-trip ❌
- ids: `[2392, 3862, 1318, 1073, 1121, 4561, 1413, 4302, 1521, 25058, 1413, 1269, 3111, 1104, 1384, 21988, 1413, 6786, 4377, 98403, 3111, 1104, 68044, 1241, 1384, 78747, 47514, 5624, 1279, 1501, 1118, 1816, 3888, 1241, 1117, 1044]`
- tokens: `['ts', 'ots', 'il', 'I', 'y', 'och', 'ac', 'uit', 'ich', 'acu', 'ac', 'at', 'itu', 'h', 'un', 'Cu', 'ac', 'uh', 'inn', 'ucat', 'itu', 'h', 'unti', 'ñ', 'un', 'ucu', 'uchi', '-S', 'al', 'ud', 'v', 'ah', 'ati', 'ñ', 'u', ',']`
- decoded: `tsotsilIyochacuitichacuacatituhunCuacuhinnucatituhuntiñunucuuchi-Saludvahatiñu,`

**Qwen3.8** — 42 tokens, round-trip ✅
- ids: `[2491, 2333, 319, 353, 15560, 13127, 272, 2983, 72, 13127, 192745, 7993, 72, 200642, 354, 7061, 34, 4144, 6656, 40183, 10589, 7993, 72, 200642, 354, 8717, 5476, 84, 10589, 6656, 84, 24977, 471, 16737, 643, 343, 13154, 8717, 5476, 84] ...`
- tokens: `['ts', 'ots', 'il', 'ĠI', 'yo', 'Ġcha', 'Ġc', 'uit', 'i', 'Ġcha', 'Ġcua', 'Ġcat', 'i', 'Ġtuh', 'un', 'ĠâĢ¢', 'C', 'ua', 'Ġcu', 'hin', 'Ġnu', 'Ġcat', 'i', 'Ġtuh', 'un', 'Ġti', 'Ã±', 'u', 'Ġnu', 'Ġcu', 'u', 'Ġchi', 'Ġ-', 'Sal', 'ud', 'Ġv', 'aha', 'Ġti', 'Ã±', 'u'] ...`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

**DeepSeek-V4-Flash** — 46 tokens, round-trip ✅
- ids: `[1648, 3153, 321, 342, 14371, 15782, 274, 4202, 75, 15782, 274, 5207, 274, 6746, 259, 5808, 371, 2397, 37, 5207, 274, 5808, 261, 12949, 274, 6746, 259, 5808, 371, 20608, 5119, 87, 12949, 6087, 87, 23442, 565, 25166, 519, 374] ...`
- tokens: `['ts', 'ots', 'il', 'ĠI', 'yo', 'Ġcha', 'Ġc', 'uit', 'i', 'Ġcha', 'Ġc', 'ua', 'Ġc', 'ati', 'Ġt', 'uh', 'un', 'ĠâĢ¢', 'C', 'ua', 'Ġc', 'uh', 'in', 'Ġnu', 'Ġc', 'ati', 'Ġt', 'uh', 'un', 'Ġti', 'Ã±', 'u', 'Ġnu', 'Ġcu', 'u', 'Ġchi', 'Ġ-', 'Sal', 'ud', 'Ġv'] ...`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

**GLM-5.2** — 45 tokens, round-trip ✅
- ids: `[2576, 2412, 321, 358, 16019, 13508, 272, 3083, 72, 13508, 272, 4284, 8250, 72, 9760, 71, 359, 7288, 34, 4284, 6871, 41322, 10903, 8250, 72, 9760, 71, 359, 8985, 5653, 84, 10903, 6871, 84, 25718, 481, 17225, 661, 348, 13537] ...`
- tokens: `['ts', 'ots', 'il', 'ĠI', 'yo', 'Ġcha', 'Ġc', 'uit', 'i', 'Ġcha', 'Ġc', 'ua', 'Ġcat', 'i', 'Ġtu', 'h', 'un', 'ĠâĢ¢', 'C', 'ua', 'Ġcu', 'hin', 'Ġnu', 'Ġcat', 'i', 'Ġtu', 'h', 'un', 'Ġti', 'Ã±', 'u', 'Ġnu', 'Ġcu', 'u', 'Ġchi', 'Ġ-', 'Sal', 'ud', 'Ġv', 'aha'] ...`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

**Kimi K2.6** — 46 tokens, round-trip ✅
- ids: `[1891, 3986, 334, 374, 18009, 28833, 275, 5641, 72, 28833, 275, 6972, 10975, 72, 258, 16248, 445, 18455, 34, 6972, 275, 16248, 259, 25181, 10975, 72, 258, 16248, 445, 24468, 13740, 84, 25181, 22472, 84, 56071, 635, 40453, 803, 437] ...`
- tokens: `['ts', 'ots', 'il', 'ĠI', 'yo', 'Ġcha', 'Ġc', 'uit', 'i', 'Ġcha', 'Ġc', 'ua', 'Ġcat', 'i', 'Ġt', 'uh', 'un', 'ĠâĢ¢', 'C', 'ua', 'Ġc', 'uh', 'in', 'Ġnu', 'Ġcat', 'i', 'Ġt', 'uh', 'un', 'Ġti', 'Ã±', 'u', 'Ġnu', 'Ġcu', 'u', 'Ġchi', 'Ġ-', 'Sal', 'ud', 'Ġv'] ...`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

**NLLB-200** — 34 tokens, round-trip ❌
- ids: `[863, 3798, 73, 20739, 1774, 902, 470, 1774, 25255, 185066, 334, 2043, 2572, 248181, 253, 29, 70035, 713, 185066, 334, 2043, 206, 15119, 713, 158539, 1001, 89, 35229, 247, 165645, 206, 15119, 248079, 622]`
- tokens: `['▁ts', 'ots', 'il', '▁Iyo', '▁cha', '▁cu', 'iti', '▁cha', '▁cua', '▁cati', '▁tu', 'hun', '▁•', 'C', 'ua', '▁c', 'uhin', '▁nu', '▁cati', '▁tu', 'hun', '▁ti', 'ñu', '▁nu', '▁cuu', '▁chi', '▁-', 'Sal', 'ud', '▁vaha', '▁ti', 'ñu', ',', '▁...']`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

**ByT5 (pure byte-level)** — 107 tokens, round-trip ✅
- ids: `[119, 118, 114, 119, 118, 108, 111, 35, 76, 124, 114, 35, 102, 107, 100, 35, 102, 120, 108, 119, 108, 35, 102, 107, 100, 35, 102, 120, 100, 35, 102, 100, 119, 108, 35, 119, 120, 107, 120, 113] ...`
- tokens: `['t', 's', 'o', 't', 's', 'i', 'l', ' ', 'I', 'y', 'o', ' ', 'c', 'h', 'a', ' ', 'c', 'u', 'i', 't', 'i', ' ', 'c', 'h', 'a', ' ', 'c', 'u', 'a', ' ', 'c', 'a', 't', 'i', ' ', 't', 'u', 'h', 'u', 'n'] ...`
- decoded: `tsotsil Iyo cha cuiti cha cua cati tuhun •Cua cuhin nu cati tuhun tiñu nu cuu chi -Salud vaha tiñu, …`

---
### mxv — Tuꞌun Savi de Metlatónoc y Cochoapa el Grande, Tuꞌun savi

**Source text (first 100 chars):**
> Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …

**Tachiwin (ours)** — 37 tokens, round-trip ✅
- ids: `[1776, 31215, 8774, 1354, 782, 3379, 571, 8774, 333, 1367, 913, 599, 1131, 755, 1042, 9072, 2934, 7935, 34145, 21854, 14783, 620, 57367, 561, 1998, 21854, 14783, 620, 3454, 1367, 913, 599, 1131, 755, 1042, 9072, 1506]`
- tokens: `['Nd', 'Ã¡Ã¡Ġt', "u'unĠ", 'ja', 'aĠk', 'Ã¡ch', 'it', "u'unĠ", 'T', 'ÃºÃº', 'Ġv', 'aj', 'iĠs', 'av', 'iĠx', 'Ã©eĠ', '...Ġ', 'Â¿N', 'Ã¡Ã¡Ġk', 'ÃºuĠj', 'aaĠs', "a'", 'Ã³?', 'Ġn', 'Ã¡k', 'ÃºuĠj', 'aaĠs', "a'", 'Ã³Ġt', 'ÃºÃº', 'Ġv', 'aj', 'iĠs', 'av', 'iĠx', 'Ã©eĠ', 'âĢ¦']`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

**GPT-2** — 59 tokens, round-trip ✅
- ids: `[45, 67, 6557, 6557, 12777, 6, 403, 474, 7252, 479, 6557, 354, 34272, 6, 403, 309, 21356, 21356, 410, 26436, 6799, 72, 2124, 22161, 2644, 1587, 123, 45, 6557, 6557, 479, 21356, 84, 474, 7252, 473, 6, 10205, 30, 299] ...`
- tokens: `['N', 'd', 'Ã¡', 'Ã¡', 'Ġtu', "'", 'un', 'Ġj', 'aa', 'Ġk', 'Ã¡', 'ch', 'itu', "'", 'un', 'ĠT', 'Ãº', 'Ãº', 'Ġv', 'aji', 'Ġsav', 'i', 'Ġx', 'Ã©e', 'Ġ...', 'ĠÂ', '¿', 'N', 'Ã¡', 'Ã¡', 'Ġk', 'Ãº', 'u', 'Ġj', 'aa', 'Ġsa', "'", 'Ã³', '?', 'Ġn'] ...`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 52 tokens, round-trip ✅
- ids: `[40937, 1995, 1995, 9964, 22827, 503, 5418, 597, 54161, 33462, 22827, 350, 6792, 6792, 348, 42888, 274, 6321, 865, 8047, 2564, 29386, 45, 1995, 1995, 597, 6792, 84, 503, 5418, 829, 6, 1832, 30, 308, 72542, 6792, 84, 503, 5418] ...`
- tokens: `['Nd', 'á', 'á', ' tu', "'un", ' j', 'aa', ' k', 'ách', 'itu', "'un", ' T', 'ú', 'ú', ' v', 'aji', ' s', 'avi', ' x', 'ée', ' ...', ' ¿', 'N', 'á', 'á', ' k', 'ú', 'u', ' j', 'aa', ' sa', "'", 'ó', '?', ' n', 'ák', 'ú', 'u', ' j', 'aa'] ...`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

**GPT-4o / GPT-5.x (o200k_base)** — 50 tokens, round-trip ✅
- ids: `[41568, 449, 449, 3334, 9788, 3165, 64, 372, 15933, 7642, 9788, 149175, 1042, 323, 16223, 5139, 72, 1215, 2894, 2550, 12873, 45, 449, 449, 172275, 84, 3165, 64, 880, 6, 531, 30, 16313, 74, 1042, 84, 3165, 64, 880, 6] ...`
- tokens: `['Nd', 'á', 'á', ' tu', "'un", ' ja', 'a', ' k', 'ách', 'itu', "'un", ' Tú', 'ú', ' v', 'aji', ' sav', 'i', ' x', 'ée', ' ...', ' ¿', 'N', 'á', 'á', ' kú', 'u', ' ja', 'a', ' sa', "'", 'ó', '?', ' ná', 'k', 'ú', 'u', ' ja', 'a', ' sa', "'"] ...`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

**Gemma 4** — 51 tokens, round-trip ✅
- ids: `[91032, 236898, 236898, 4379, 236789, 602, 4828, 236746, 620, 13121, 12829, 236789, 602, 147012, 237066, 566, 20591, 5224, 236747, 1123, 3190, 3729, 7196, 236111, 236898, 194216, 236756, 4828, 236746, 890, 236789, 236916, 236881, 538, 18213, 237066, 236756, 4828, 236746, 890] ...`
- tokens: `['Nd', 'á', 'á', '▁tu', "'", 'un', '▁ja', 'a', '▁k', 'ách', 'itu', "'", 'un', '▁Tú', 'ú', '▁v', 'aji', '▁sav', 'i', '▁x', 'ée', '▁...', '▁¿', 'Ná', 'á', '▁kú', 'u', '▁ja', 'a', '▁sa', "'", 'ó', '?', '▁n', 'ák', 'ú', 'u', '▁ja', 'a', '▁sa'] ...`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

**Meta Muse Glimmer** — 49 tokens, round-trip ✅
- ids: `[104618, 463, 463, 4370, 10722, 4088, 77, 383, 5262, 3086, 10722, 129515, 1270, 326, 22585, 6236, 85, 831, 3098, 2599, 12078, 58, 463, 463, 180964, 97, 4088, 77, 1196, 19, 507, 43, 155336, 1270, 97, 4088, 77, 1196, 19, 507] ...`
- tokens: `['Nd', 'Ã¡', 'Ã¡', 'Ġtu', "'un", 'Ġja', 'a', 'Ġk', 'Ã¡ch', 'itu', "'un", 'ĠTÃº', 'Ãº', 'Ġv', 'aji', 'Ġsav', 'i', 'Ġx', 'Ã©e', 'Ġ...', 'ĠÂ¿', 'N', 'Ã¡', 'Ã¡', 'ĠkÃº', 'u', 'Ġja', 'a', 'Ġsa', "'", 'Ã³', '?', 'ĠnÃ¡k', 'Ãº', 'u', 'Ġja', 'a', 'Ġsa', "'", 'Ã³'] ...`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

**Mistral Large 3** — 50 tokens, round-trip ❌
- ids: `[1078, 1100, 1225, 1225, 17391, 4783, 2922, 1489, 1225, 1331, 3111, 4783, 1084, 1250, 1250, 36239, 1275, 1430, 2111, 1233, 1101, 2880, 1191, 1078, 1225, 1225, 1107, 1250, 68413, 8528, 1039, 1243, 1063, 1110, 1225, 1107, 1250, 68413, 8528, 1039] ...`
- tokens: `['N', 'd', 'á', 'á', 'tu', "'un", 'ja', 'ak', 'á', 'ch', 'itu', "'un", 'T', 'ú', 'ú', 'vaj', 'is', 'av', 'ix', 'é', 'e', '...', '¿', 'N', 'á', 'á', 'k', 'ú', 'uja', 'asa', "'", 'ó', '?', 'n', 'á', 'k', 'ú', 'uja', 'asa', "'"] ...`
- decoded: `Ndáátu'unjaakáchitu'unTúúvajisavixée...¿Náákúujaasa'ó?nákúujaasa'ótúúvajisavixée`

**Qwen3.8** — 50 tokens, round-trip ✅
- ids: `[38516, 1886, 1886, 9473, 21372, 492, 5137, 580, 51279, 31294, 21372, 179314, 6445, 343, 40409, 274, 5997, 830, 7639, 2423, 27368, 45, 1886, 1886, 580, 6445, 84, 492, 5137, 796, 6, 1731, 30, 167519, 6445, 84, 492, 5137, 796, 6] ...`
- tokens: `['Nd', 'Ã¡', 'Ã¡', 'Ġtu', "'un", 'Ġj', 'aa', 'Ġk', 'Ã¡ch', 'itu', "'un", 'ĠTÃº', 'Ãº', 'Ġv', 'aji', 'Ġs', 'avi', 'Ġx', 'Ã©e', 'Ġ...', 'ĠÂ¿', 'N', 'Ã¡', 'Ã¡', 'Ġk', 'Ãº', 'u', 'Ġj', 'aa', 'Ġsa', "'", 'Ã³', '?', 'ĠnÃ¡k', 'Ãº', 'u', 'Ġj', 'aa', 'Ġsa', "'"] ...`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

**DeepSeek-V4-Flash** — 52 tokens, round-trip ✅
- ids: `[104042, 973, 973, 9100, 20127, 597, 7478, 473, 32681, 2750, 20127, 330, 4180, 4180, 374, 39225, 8042, 75, 1527, 6049, 4588, 21075, 48, 973, 973, 473, 4180, 87, 597, 7478, 826, 9, 1109, 33, 313, 25073, 4180, 87, 597, 7478] ...`
- tokens: `['Nd', 'Ã¡', 'Ã¡', 'Ġtu', "'un", 'Ġj', 'aa', 'Ġk', 'Ã¡ch', 'itu', "'un", 'ĠT', 'Ãº', 'Ãº', 'Ġv', 'aji', 'Ġsav', 'i', 'Ġx', 'Ã©e', 'Ġ...', 'ĠÂ¿', 'N', 'Ã¡', 'Ã¡', 'Ġk', 'Ãº', 'u', 'Ġj', 'aa', 'Ġsa', "'", 'Ã³', '?', 'Ġn', 'Ã¡k', 'Ãº', 'u', 'Ġj', 'aa'] ...`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

**GLM-5.2** — 52 tokens, round-trip ✅
- ids: `[39621, 1953, 1953, 9760, 21997, 502, 5305, 595, 52709, 32217, 21997, 350, 6654, 6654, 348, 41552, 274, 6190, 856, 7888, 2503, 28189, 45, 1953, 1953, 595, 6654, 84, 502, 5305, 822, 6, 1794, 30, 308, 70898, 6654, 84, 502, 5305] ...`
- tokens: `['Nd', 'Ã¡', 'Ã¡', 'Ġtu', "'un", 'Ġj', 'aa', 'Ġk', 'Ã¡ch', 'itu', "'un", 'ĠT', 'Ãº', 'Ãº', 'Ġv', 'aji', 'Ġs', 'avi', 'Ġx', 'Ã©e', 'Ġ...', 'ĠÂ¿', 'N', 'Ã¡', 'Ã¡', 'Ġk', 'Ãº', 'u', 'Ġj', 'aa', 'Ġsa', "'", 'Ã³', '?', 'Ġn', 'Ã¡k', 'Ãº', 'u', 'Ġj', 'aa'] ...`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

**Kimi K2.6** — 53 tokens, round-trip ✅
- ids: `[80576, 3187, 3187, 19977, 46723, 712, 7028, 718, 102488, 22845, 46723, 377, 9654, 9654, 437, 53947, 278, 10730, 1288, 17461, 6118, 159006, 45, 3187, 3187, 718, 9654, 84, 712, 7028, 1271, 6, 3752, 30, 326, 63204, 9654, 84, 712, 7028] ...`
- tokens: `['Nd', 'Ã¡', 'Ã¡', 'Ġtu', "'un", 'Ġj', 'aa', 'Ġk', 'Ã¡ch', 'itu', "'un", 'ĠT', 'Ãº', 'Ãº', 'Ġv', 'aji', 'Ġs', 'avi', 'Ġx', 'Ã©e', 'Ġ...', 'ĠÂ¿', 'N', 'Ã¡', 'Ã¡', 'Ġk', 'Ãº', 'u', 'Ġj', 'aa', 'Ġsa', "'", 'Ã³', '?', 'Ġn', 'Ã¡k', 'Ãº', 'u', 'Ġj', 'aa'] ...`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

**NLLB-200** — 46 tokens, round-trip ❌
- ids: `[3112, 248140, 248140, 334, 248116, 24, 64729, 8, 3790, 734, 248116, 24, 40926, 248255, 287, 320, 125420, 397, 2569, 622, 2247, 248098, 248140, 248140, 19619, 248068, 64729, 127, 248116, 248179, 248130, 1785, 28643, 248068, 64729, 127, 248116, 248179, 4020, 248255] ...`
- tokens: `['▁Nd', 'á', 'á', '▁tu', "'", 'un', '▁jaa', '▁k', 'ách', 'itu', "'", 'un', '▁Tú', 'ú', '▁va', 'ji', '▁savi', '▁x', 'ée', '▁...', '▁¿', 'N', 'á', 'á', '▁kú', 'u', '▁jaa', '▁sa', "'", 'ó', '?', '▁ná', 'kú', 'u', '▁jaa', '▁sa', "'", 'ó', '▁tú', 'ú'] ...`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

**ByT5 (pure byte-level)** — 120 tokens, round-trip ✅
- ids: `[81, 103, 198, 164, 198, 164, 35, 119, 120, 42, 120, 113, 35, 109, 100, 100, 35, 110, 198, 164, 102, 107, 108, 119, 120, 42, 120, 113, 35, 87, 198, 189, 198, 189, 35, 121, 100, 109, 108, 35] ...`
- tokens: `['N', 'd', 'Ã', '¡', 'Ã', '¡', ' ', 't', 'u', "'", 'u', 'n', ' ', 'j', 'a', 'a', ' ', 'k', 'Ã', '¡', 'c', 'h', 'i', 't', 'u', "'", 'u', 'n', ' ', 'T', 'Ã', 'º', 'Ã', 'º', ' ', 'v', 'a', 'j', 'i', ' '] ...`
- decoded: `Ndáá tu'un jaa káchitu'un Túú vaji savi xée ... ¿Náá kúu jaa sa'ó? nákúu jaa sa'ó túú vaji savi xée …`

---
### miy — Tu̱n savi̱ꞌ Tu̱tyoo̱ꞌ

**Source text (first 100 chars):**
> Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …

**Tachiwin (ours)** — 37 tokens, round-trip ✅
- ids: `[333, 2837, 364, 746, 844, 39758, 367, 2539, 1039, 735, 798, 1237, 820, 1819, 905, 866, 958, 6848, 556, 5271, 6727, 622, 18568, 7514, 3004, 3423, 1111, 577, 7590, 3454, 2901, 905, 6113, 3004, 775, 2837, 1506]`
- tokens: `['T', 'uâĢĻunĠ', 's', 'aâĢĻ', 'Ã¡nĠ', 'Ã¹nĠ', 'v', 'Ã¡s', 'aĠÃ±', 'ik', 'ach', 'iĠÃ±', 'aĠx', 'iâĢĻ', 'ÃŃnĠ', 'tu', 'Â´', 'unĠs', 'Ã¡', 'vÃ¬', ',ĠchiĠ', 'si', 'ÃŃnĠk', 'Ã¡âĢĻ', 'anĠy', 'o,Ġt', 'Ã¹', 'âĢĻ', 'unĠy', 'Ã³Ġt', 'aĠsi', 'ÃŃnĠ', 'kaâĢĻ', 'anĠy', 'oĠt', 'uâĢĻunĠ', 'âĢ¦']`
- decoded: `Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …`

**GPT-2** — 66 tokens, round-trip ✅
- ids: `[47247, 447, 247, 403, 473, 447, 247, 21162, 6184, 117, 77, 410, 6557, 11400, 6184, 109, 1134, 14299, 6184, 109, 64, 2124, 72, 447, 247, 39588, 12777, 18265, 403, 264, 6557, 85, 127, 105, 11, 33166, 33721, 39588, 479, 6557] ...`
- tokens: `['Tu', 'âĢ', 'Ļ', 'un', 'Ġsa', 'âĢ', 'Ļ', 'Ã¡n', 'ĠÃ', '¹', 'n', 'Ġv', 'Ã¡', 'sa', 'ĠÃ', '±', 'ik', 'achi', 'ĠÃ', '±', 'a', 'Ġx', 'i', 'âĢ', 'Ļ', 'ÃŃn', 'Ġtu', 'Â´', 'un', 'Ġs', 'Ã¡', 'v', 'Ã', '¬', ',', 'Ġchi', 'Ġsi', 'ÃŃn', 'Ġk', 'Ã¡'] ...`
- decoded: `Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 50 tokens, round-trip ✅
- ids: `[54071, 29719, 829, 529, 11644, 1717, 117, 77, 348, 94199, 1717, 109, 1609, 31464, 1717, 109, 64, 38690, 529, 25196, 9964, 29211, 359, 274, 1995, 85, 24439, 11, 26883, 4502, 25196, 597, 1995, 88161, 30596, 11, 259, 15273, 29719, 379] ...`
- tokens: `['Tu', '’un', ' sa', '’', 'án', ' �', '�', 'n', ' v', 'ása', ' �', '�', 'ik', 'achi', ' �', '�', 'a', ' xi', '’', 'ín', ' tu', '´', 'un', ' s', 'á', 'v', 'ì', ',', ' chi', ' si', 'ín', ' k', 'á', '’an', ' yo', ',', ' t', 'ù', '’un', ' y'] ...`
- decoded: `Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …`

**GPT-4o / GPT-5.x (o200k_base)** — 43 tokens, round-trip ✅
- ids: `[32220, 9073, 880, 438, 3712, 75101, 323, 58875, 47973, 507, 39424, 47973, 64, 26869, 438, 7327, 3334, 14737, 373, 265, 18267, 3790, 11, 13069, 1784, 7327, 131417, 33653, 7243, 11, 148808, 9073, 342, 531, 2868, 1784, 7327, 1908, 33653, 7243] ...`
- tokens: `['Tu', '’un', ' sa', '’', 'án', ' ùn', ' v', 'ása', ' ñ', 'ik', 'achi', ' ñ', 'a', ' xi', '’', 'ín', ' tu', '´', 'un', ' s', 'áv', 'ì', ',', ' chi', ' si', 'ín', ' ká', '’an', ' yo', ',', ' tù', '’un', ' y', 'ó', ' ta', ' si', 'ín', ' ka', '’an', ' yo'] ...`
- decoded: `Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …`

**Gemma 4** — 49 tokens, round-trip ✅
- ids: `[21831, 236858, 602, 890, 236858, 3238, 120684, 236749, 566, 45297, 131079, 727, 24914, 236743, 10560, 40702, 236858, 7893, 4379, 239111, 602, 503, 15651, 237241, 236764, 8665, 2083, 7893, 150050, 236858, 508, 12385, 236764, 90471, 236858, 602, 570, 236916, 5787, 2083] ...`
- tokens: `['Tu', '’', 'un', '▁sa', '’', 'án', '▁ù', 'n', '▁v', 'ása', '▁ñ', 'ik', 'achi', '▁', 'ña', '▁xi', '’', 'ín', '▁tu', '´', 'un', '▁s', 'áv', 'ì', ',', '▁chi', '▁si', 'ín', '▁ká', '’', 'an', '▁yo', ',', '▁tù', '’', 'un', '▁y', 'ó', '▁ta', '▁si'] ...`
- decoded: `Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[37774, 9385, 1196, 524, 2112, 141768, 90, 326, 23953, 131440, 558, 45476, 131440, 77, 39010, 524, 5757, 4370, 23900, 309, 268, 9044, 2077, 24, 9552, 1567, 5757, 96125, 49580, 18686, 24, 47458, 9385, 386, 507, 4832, 1567, 5757, 5233, 49580] ...`
- tokens: `['Tu', 'âĢĻun', 'Ġsa', 'âĢĻ', 'Ã¡n', 'ĠÃ¹', 'n', 'Ġv', 'Ã¡sa', 'ĠÃ±', 'ik', 'achi', 'ĠÃ±', 'a', 'Ġxi', 'âĢĻ', 'ÃŃn', 'Ġtu', 'Â´', 'un', 'Ġs', 'Ã¡v', 'Ã¬', ',', 'Ġchi', 'Ġsi', 'ÃŃn', 'ĠkÃ¡', 'âĢĻan', 'Ġyo', ',', 'ĠtÃ¹', 'âĢĻun', 'Ġy', 'Ã³', 'Ġta', 'Ġsi', 'ÃŃn', 'Ġka', 'âĢĻan'] ...`
- decoded: `Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …`

**Mistral Large 3** — 44 tokens, round-trip ❌
- ids: `[31155, 6679, 1097, 1225, 1110, 1249, 1110, 1118, 1225, 7839, 1241, 1552, 46985, 1241, 2753, 1105, 1237, 1684, 1117, 1180, 6679, 1225, 1118, 1236, 1044, 1331, 6364, 1237, 128505, 1225, 2653, 1111, 26201, 1249, 72437, 1243, 1116, 5809, 1237, 1110] ...`
- tokens: `['Tu', 'uns', 'a', 'á', 'n', 'ù', 'n', 'v', 'á', 'sa', 'ñ', 'ik', 'achi', 'ñ', 'ax', 'i', 'í', 'nt', 'u', '´', 'uns', 'á', 'v', 'ì', ',', 'ch', 'isi', 'í', 'nk', 'á', 'any', 'o', ',t', 'ù', 'uny', 'ó', 't', 'asi', 'í', 'n'] ...`
- decoded: `Tuunsaánùnvásañikachiñaxiíntu´unsávì,chisiínkáanyo,tùunyótasiínkaanyotuun`

**Qwen3.8** — 48 tokens, round-trip ✅
- ids: `[51193, 27684, 796, 515, 11062, 1624, 117, 77, 343, 89893, 1624, 109, 1524, 29375, 1624, 109, 64, 36346, 515, 23456, 9473, 27199, 354, 274, 149303, 22796, 11, 24977, 4259, 23456, 580, 1886, 84057, 28534, 11, 182175, 27684, 374, 1731, 9171] ...`
- tokens: `['Tu', 'âĢĻun', 'Ġsa', 'âĢĻ', 'Ã¡n', 'ĠÃ', '¹', 'n', 'Ġv', 'Ã¡sa', 'ĠÃ', '±', 'ik', 'achi', 'ĠÃ', '±', 'a', 'Ġxi', 'âĢĻ', 'ÃŃn', 'Ġtu', 'Â´', 'un', 'Ġs', 'Ã¡v', 'Ã¬', ',', 'Ġchi', 'Ġsi', 'ÃŃn', 'Ġk', 'Ã¡', 'âĢĻan', 'Ġyo', ',', 'ĠtÃ¹', 'âĢĻun', 'Ġy', 'Ã³', 'Ġta'] ...`
- decoded: `Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …`

**DeepSeek-V4-Flash** — 52 tokens, round-trip ✅
- ids: `[45533, 442, 371, 826, 442, 6339, 1067, 120, 80, 374, 49189, 110007, 635, 38689, 110007, 67, 44357, 442, 10390, 9100, 18636, 371, 269, 17604, 10910, 14, 23442, 3152, 10390, 473, 973, 442, 276, 48748, 14, 259, 8841, 442, 371, 383] ...`
- tokens: `['Tu', 'âĢĻ', 'un', 'Ġsa', 'âĢĻ', 'Ã¡n', 'ĠÃ', '¹', 'n', 'Ġv', 'Ã¡sa', 'ĠÃ±', 'ik', 'achi', 'ĠÃ±', 'a', 'Ġxi', 'âĢĻ', 'ÃŃn', 'Ġtu', 'Â´', 'un', 'Ġs', 'Ã¡v', 'Ã¬', ',', 'Ġchi', 'Ġsi', 'ÃŃn', 'Ġk', 'Ã¡', 'âĢĻ', 'an', 'Ġyo', ',', 'Ġt', 'Ã¹', 'âĢĻ', 'un', 'Ġy'] ...`
- decoded: `Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …`

**GLM-5.2** — 49 tokens, round-trip ✅
- ids: `[52621, 28518, 822, 527, 11385, 1683, 117, 77, 348, 92318, 1683, 109, 1579, 30247, 1683, 109, 64, 37395, 527, 24148, 9760, 28014, 359, 274, 128199, 23466, 11, 25718, 4403, 24148, 595, 1953, 86340, 29385, 11, 259, 14914, 28518, 379, 1794] ...`
- tokens: `['Tu', 'âĢĻun', 'Ġsa', 'âĢĻ', 'Ã¡n', 'ĠÃ', '¹', 'n', 'Ġv', 'Ã¡sa', 'ĠÃ', '±', 'ik', 'achi', 'ĠÃ', '±', 'a', 'Ġxi', 'âĢĻ', 'ÃŃn', 'Ġtu', 'Â´', 'un', 'Ġs', 'Ã¡v', 'Ã¬', ',', 'Ġchi', 'Ġsi', 'ÃŃn', 'Ġk', 'Ã¡', 'âĢĻan', 'Ġyo', ',', 'Ġt', 'Ã¹', 'âĢĻun', 'Ġy', 'Ã³'] ...`
- decoded: `Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …`

**Kimi K2.6** — 49 tokens, round-trip ✅
- ids: `[86054, 159510, 1271, 553, 17352, 3648, 117, 77, 78491, 12140, 3648, 109, 2046, 43654, 3648, 109, 64, 51021, 553, 34752, 19977, 36557, 445, 278, 113659, 25153, 11, 56071, 13706, 34752, 718, 3187, 160486, 35064, 11, 258, 27055, 159510, 364, 3752] ...`
- tokens: `['Tu', 'âĢĻun', 'Ġsa', 'âĢĻ', 'Ã¡n', 'ĠÃ', '¹', 'n', 'ĠvÃ¡', 'sa', 'ĠÃ', '±', 'ik', 'achi', 'ĠÃ', '±', 'a', 'Ġxi', 'âĢĻ', 'ÃŃn', 'Ġtu', 'Â´', 'un', 'Ġs', 'Ã¡v', 'Ã¬', ',', 'Ġchi', 'Ġsi', 'ÃŃn', 'Ġk', 'Ã¡', 'âĢĻan', 'Ġyo', ',', 'Ġt', 'Ã¹', 'âĢĻun', 'Ġy', 'Ã³'] ...`
- decoded: `Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …`

**NLLB-200** — 46 tokens, round-trip ❌
- ids: `[2374, 3, 24, 127, 3, 856, 35025, 11394, 209, 2407, 319, 981, 18195, 3512, 3, 1621, 334, 77190, 24, 10, 6109, 248429, 248079, 1001, 219, 1621, 9619, 3, 4, 533, 248079, 33777, 3, 24, 84728, 133, 219, 1621, 99, 3] ...`
- tokens: `['▁Tu', '<unk>', 'un', '▁sa', '<unk>', 'án', '▁ùn', '▁vá', 'sa', '▁ñ', 'ika', 'chi', '▁ña', '▁xi', '<unk>', 'ín', '▁tu', '▁́', 'un', '▁s', 'áv', 'ì', ',', '▁chi', '▁si', 'ín', '▁ká', '<unk>', 'an', '▁yo', ',', '▁tù', '<unk>', 'un', '▁yó', '▁ta', '▁si', 'ín', '▁ka', '<unk>'] ...`
- decoded: `Tu<unk>un sa<unk>án ùn vása ñikachi ña xi<unk>ín tu ́un sávì, chi siín ká<unk>an yo, tù<unk>un yó ta…`

**ByT5 (pure byte-level)** — 131 tokens, round-trip ✅
- ids: `[87, 120, 229, 131, 156, 120, 113, 35, 118, 100, 229, 131, 156, 198, 164, 113, 35, 198, 188, 113, 35, 121, 198, 164, 118, 100, 35, 198, 180, 108, 110, 100, 102, 107, 108, 35, 198, 180, 100, 35] ...`
- tokens: `['T', 'u', 'â', '\x80', '\x99', 'u', 'n', ' ', 's', 'a', 'â', '\x80', '\x99', 'Ã', '¡', 'n', ' ', 'Ã', '¹', 'n', ' ', 'v', 'Ã', '¡', 's', 'a', ' ', 'Ã', '±', 'i', 'k', 'a', 'c', 'h', 'i', ' ', 'Ã', '±', 'a', ' '] ...`
- decoded: `Tu’un sa’án ùn vása ñikachi ña xi’ín tu´un sávì, chi siín ká’an yo, tù’un yó ta siín ka’an yo tu’un …`

---
### mxt — Sa'an Xiñi Savi

**Source text (first 100 chars):**
> Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…

**Tachiwin (ours)** — 34 tokens, round-trip ✅
- ids: `[23522, 746, 1236, 30904, 1711, 606, 2600, 606, 17608, 24225, 1523, 2373, 17214, 3134, 1711, 1146, 9992, 960, 18594, 370, 910, 1172, 1547, 690, 15074, 370, 910, 700, 1434, 571, 970, 746, 829, 1506]`
- tokens: `['Sav', 'aâĢĻ', 'aĠma', 'unĠv', 'ity', 'inĠ', 'chiâĢĻ', 'inĠ', 'tuâĢĻ', 'unĠch', 'aĠku', 'viĠ', 'iku', ',Ġv', 'ity', 'inĠt', 'aĠit', 'ya', 'an.ĠT', 'y', 'eâĢĻ', 'eĠk', 'aa', ':Ġ', 'Chin', 'y', 'eâĢĻ', 'iĠn', 'uĠch', 'it', 'aĠch', 'aâĢĻ', 'aĠy', 'âĢ¦']`
- decoded: `Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…`

**GPT-2** — 56 tokens, round-trip ✅
- ids: `[50, 4170, 447, 247, 64, 285, 1942, 410, 414, 259, 33166, 447, 247, 259, 12777, 447, 247, 403, 17792, 479, 84, 8903, 220, 28643, 11, 410, 414, 259, 20486, 340, 3972, 272, 13, 309, 5948, 447, 247, 68, 479, 7252] ...`
- tokens: `['S', 'ava', 'âĢ', 'Ļ', 'a', 'Ġm', 'aun', 'Ġv', 'ity', 'in', 'Ġchi', 'âĢ', 'Ļ', 'in', 'Ġtu', 'âĢ', 'Ļ', 'un', 'Ġcha', 'Ġk', 'u', 'vi', 'Ġ', 'iku', ',', 'Ġv', 'ity', 'in', 'Ġta', 'Ġit', 'ya', 'an', '.', 'ĠT', 'ye', 'âĢ', 'Ļ', 'e', 'Ġk', 'aa'] ...`
- decoded: `Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 44 tokens, round-trip ✅
- ids: `[50, 2979, 40753, 7643, 359, 348, 488, 258, 26883, 64623, 9964, 29719, 13826, 37700, 10176, 602, 12407, 11, 348, 488, 258, 9637, 433, 7911, 276, 13, 350, 9188, 67870, 597, 5418, 25, 921, 6577, 68, 529, 72, 11148, 523, 6388] ...`
- tokens: `['S', 'ava', '’a', ' ma', 'un', ' v', 'ity', 'in', ' chi', '’in', ' tu', '’un', ' cha', ' ku', 'vi', ' i', 'ku', ',', ' v', 'ity', 'in', ' ta', ' it', 'ya', 'an', '.', ' T', 'ye', '’e', ' k', 'aa', ':', ' Ch', 'iny', 'e', '’', 'i', ' nu', ' ch', 'ita'] ...`
- decoded: `Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…`

**GPT-4o / GPT-5.x (o200k_base)** — 39 tokens, round-trip ✅
- ids: `[50, 1093, 11401, 831, 373, 323, 536, 258, 13069, 15276, 3334, 9073, 7884, 2556, 4627, 58672, 11, 323, 536, 258, 2868, 480, 108884, 13, 353, 2422, 17778, 139649, 25, 1036, 46821, 29942, 4120, 549, 2580, 7884, 11401, 342, 1131]`
- tokens: `['S', 'ava', '’a', ' ma', 'un', ' v', 'ity', 'in', ' chi', '’in', ' tu', '’un', ' cha', ' ku', 'vi', ' iku', ',', ' v', 'ity', 'in', ' ta', ' it', 'yaan', '.', ' T', 'ye', '’e', ' kaa', ':', ' Ch', 'inye', '’i', ' nu', ' ch', 'ita', ' cha', '’a', ' y', '…']`
- decoded: `Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…`

**Gemma 4** — 46 tokens, round-trip ✅
- ids: `[236773, 1797, 236858, 236746, 3504, 602, 566, 665, 495, 8665, 236858, 495, 4379, 236858, 602, 8700, 10115, 4176, 7442, 236756, 236764, 566, 665, 495, 5787, 625, 168577, 236761, 558, 3177, 236858, 236744, 167742, 236787, 46036, 3177, 236858, 236747, 6713, 677] ...`
- tokens: `['S', 'ava', '’', 'a', '▁ma', 'un', '▁v', 'ity', 'in', '▁chi', '’', 'in', '▁tu', '’', 'un', '▁cha', '▁ku', 'vi', '▁ik', 'u', ',', '▁v', 'ity', 'in', '▁ta', '▁it', 'yaan', '.', '▁T', 'ye', '’', 'e', '▁kaa', ':', '▁Chin', 'ye', '’', 'i', '▁nu', '▁ch'] ...`
- decoded: `Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…`

**Meta Muse Glimmer** — 41 tokens, round-trip ✅
- ids: `[63, 1330, 14258, 2228, 309, 326, 520, 259, 9552, 11291, 4370, 9385, 11192, 9170, 5028, 6896, 97, 24, 326, 520, 259, 4832, 119841, 4850, 26, 350, 4593, 18094, 5233, 77, 38, 69440, 4593, 70687, 3884, 522, 2634, 11192, 14258, 386] ...`
- tokens: `['S', 'ava', 'âĢĻa', 'Ġma', 'un', 'Ġv', 'ity', 'in', 'Ġchi', 'âĢĻin', 'Ġtu', 'âĢĻun', 'Ġcha', 'Ġku', 'vi', 'Ġik', 'u', ',', 'Ġv', 'ity', 'in', 'Ġta', 'Ġity', 'aan', '.', 'ĠT', 'ye', 'âĢĻe', 'Ġka', 'a', ':', 'ĠChin', 'ye', 'âĢĻi', 'Ġnu', 'Ġch', 'ita', 'Ġcha', 'âĢĻa', 'Ġy'] ...`
- decoded: `Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…`

**Mistral Large 3** — 30 tokens, round-trip ❌
- ids: `[1083, 2245, 3490, 1384, 69669, 51410, 1594, 1117, 8919, 19179, 2719, 15636, 42129, 1532, 15321, 1532, 9228, 6847, 6857, 2166, 17498, 1058, 2814, 1259, 6857, 1259, 2399, 1276, 34495, 1417]`
- tokens: `['S', 'ava', 'ama', 'un', 'vity', 'inchi', 'int', 'u', 'unch', 'aku', 'vi', 'iku', ',v', 'ity', 'inta', 'ity', 'aan', '.T', 'ye', 'ek', 'aa', ':', 'Ch', 'in', 'ye', 'in', 'uch', 'it', 'acha', 'ay']`
- decoded: `Savaamaunvityinchiintuunchakuviiku,vityintaityaan.Tyeekaa:Chinyeinuchitachaay`

**Qwen3.8** — 44 tokens, round-trip ✅
- ids: `[50, 2813, 38341, 7256, 354, 343, 477, 258, 24977, 61377, 9473, 27684, 13127, 35390, 9676, 585, 11788, 11, 343, 477, 258, 9171, 424, 7509, 276, 13, 345, 8739, 64515, 580, 5137, 25, 882, 6239, 68, 515, 72, 10589, 509, 6059] ...`
- tokens: `['S', 'ava', 'âĢĻa', 'Ġma', 'un', 'Ġv', 'ity', 'in', 'Ġchi', 'âĢĻin', 'Ġtu', 'âĢĻun', 'Ġcha', 'Ġku', 'vi', 'Ġi', 'ku', ',', 'Ġv', 'ity', 'in', 'Ġta', 'Ġit', 'ya', 'an', '.', 'ĠT', 'ye', 'âĢĻe', 'Ġk', 'aa', ':', 'ĠCh', 'iny', 'e', 'âĢĻ', 'i', 'Ġnu', 'Ġch', 'ita'] ...`
- decoded: `Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…`

**DeepSeek-V4-Flash** — 49 tokens, round-trip ✅
- ids: `[53, 3602, 442, 67, 5164, 371, 374, 481, 261, 23442, 442, 261, 9100, 442, 371, 15782, 25079, 7372, 223, 16251, 14, 374, 481, 261, 7875, 436, 4789, 276, 16, 330, 8863, 442, 71, 473, 7478, 28, 899, 7166, 71, 442] ...`
- tokens: `['S', 'ava', 'âĢĻ', 'a', 'Ġma', 'un', 'Ġv', 'ity', 'in', 'Ġchi', 'âĢĻ', 'in', 'Ġtu', 'âĢĻ', 'un', 'Ġcha', 'Ġku', 'vi', 'Ġ', 'iku', ',', 'Ġv', 'ity', 'in', 'Ġta', 'Ġit', 'ya', 'an', '.', 'ĠT', 'ye', 'âĢĻ', 'e', 'Ġk', 'aa', ':', 'ĠCh', 'iny', 'e', 'âĢĻ'] ...`
- decoded: `Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…`

**GLM-5.2** — 44 tokens, round-trip ✅
- ids: `[50, 2907, 39438, 7491, 359, 348, 487, 258, 25718, 63070, 9760, 28518, 13508, 36412, 9966, 600, 12127, 11, 348, 487, 258, 9446, 432, 7755, 276, 13, 350, 9008, 66284, 595, 5305, 25, 910, 6441, 68, 527, 72, 10903, 521, 6255] ...`
- tokens: `['S', 'ava', 'âĢĻa', 'Ġma', 'un', 'Ġv', 'ity', 'in', 'Ġchi', 'âĢĻin', 'Ġtu', 'âĢĻun', 'Ġcha', 'Ġku', 'vi', 'Ġi', 'ku', ',', 'Ġv', 'ity', 'in', 'Ġta', 'Ġit', 'ya', 'an', '.', 'ĠT', 'ye', 'âĢĻe', 'Ġk', 'aa', ':', 'ĠCh', 'iny', 'e', 'âĢĻ', 'i', 'Ġnu', 'Ġch', 'ita'] ...`
- decoded: `Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…`

**Kimi K2.6** — 47 tokens, round-trip ✅
- ids: `[50, 2519, 161537, 14009, 445, 437, 589, 259, 56071, 553, 259, 19977, 159510, 28833, 718, 7493, 72, 1032, 15759, 11, 437, 589, 259, 17653, 483, 8903, 279, 13, 377, 12927, 553, 68, 718, 7028, 25, 1368, 9532, 68, 553, 72] ...`
- tokens: `['S', 'ava', 'âĢĻa', 'Ġma', 'un', 'Ġv', 'ity', 'in', 'Ġchi', 'âĢĻ', 'in', 'Ġtu', 'âĢĻun', 'Ġcha', 'Ġk', 'uv', 'i', 'Ġi', 'ku', ',', 'Ġv', 'ity', 'in', 'Ġta', 'Ġit', 'ya', 'an', '.', 'ĠT', 'ye', 'âĢĻ', 'e', 'Ġk', 'aa', ':', 'ĠCh', 'iny', 'e', 'âĢĻ', 'i'] ...`
- decoded: `Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…`

**NLLB-200** — 42 tokens, round-trip ❌
- ids: `[131780, 3, 248060, 112, 24, 27, 2495, 12, 1001, 3, 12, 334, 3, 24, 1774, 237094, 12337, 248079, 27, 2495, 12, 133, 796, 22586, 248075, 109, 187, 3, 248061, 12750, 248144, 8696, 187, 3, 248062, 713, 160457, 1774, 3, 248060] ...`
- tokens: `['▁Sava', '<unk>', 'a', '▁ma', 'un', '▁v', 'ity', 'in', '▁chi', '<unk>', 'in', '▁tu', '<unk>', 'un', '▁cha', '▁kuvi', '▁iku', ',', '▁v', 'ity', 'in', '▁ta', '▁it', 'yaan', '.', '▁T', 'ye', '<unk>', 'e', '▁kaa', ':', '▁Chin', 'ye', '<unk>', 'i', '▁nu', '▁chita', '▁cha', '<unk>', 'a'] ...`
- decoded: `Sava<unk>a maun vityin chi<unk>in tu<unk>un cha kuvi iku, vityin ta ityaan. Tye<unk>e kaa: Chinye<un…`

**ByT5 (pure byte-level)** — 115 tokens, round-trip ✅
- ids: `[86, 100, 121, 100, 229, 131, 156, 100, 35, 112, 100, 120, 113, 35, 121, 108, 119, 124, 108, 113, 35, 102, 107, 108, 229, 131, 156, 108, 113, 35, 119, 120, 229, 131, 156, 120, 113, 35, 102, 107] ...`
- tokens: `['S', 'a', 'v', 'a', 'â', '\x80', '\x99', 'a', ' ', 'm', 'a', 'u', 'n', ' ', 'v', 'i', 't', 'y', 'i', 'n', ' ', 'c', 'h', 'i', 'â', '\x80', '\x99', 'i', 'n', ' ', 't', 'u', 'â', '\x80', '\x99', 'u', 'n', ' ', 'c', 'h'] ...`
- decoded: `Sava’a maun vityin chi’in tu’un cha kuvi iku, vityin ta ityaan. Tye’e kaa: Chinye’i nu chita cha’a y…`

---
### mza — Tu'un va'a

**Source text (first 100 chars):**
> TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…

**Tachiwin (ours)** — 58 tokens, round-trip ✅
- ids: `[333, 4016, 334, 1018, 11769, 1018, 3388, 14978, 2707, 322, 1018, 9179, 2271, 17859, 314, 1243, 25888, 2707, 322, 1018, 42218, 314, 19741, 577, 1162, 2271, 1544, 11769, 1018, 11769, 2598, 314, 958, 34701, 1018, 26146, 1022, 334, 958, 3241] ...`
- tokens: `['T', 'UT', 'U', 'ĠN', 'UU', 'ĠN', 'DI', 'SO', 'ĠY', 'I', 'ĠN', 'AJ', 'AĠ', 'KU', 'A', 'ĠI', 'YO', 'ĠY', 'I', 'ĠN', 'AĠJ', 'A', 'âĢĻA', 'âĢĻ', 'ĠM', 'AĠ', 'Ãĳ', 'UU', 'ĠN', 'UU', 'ĠK', 'A', 'Â´', 'ÃģN', 'ĠN', 'AâĢĻ', 'ĠT', 'U', 'Â´', 'UN'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…`

**GPT-2** — 68 tokens, round-trip ✅
- ids: `[51, 3843, 52, 399, 30100, 25524, 40734, 575, 40, 11746, 37048, 509, 34970, 314, 56, 46, 575, 40, 11746, 41722, 447, 247, 32, 447, 247, 8779, 6184, 239, 30100, 399, 30100, 509, 32, 18265, 127, 223, 45, 11746, 447, 247] ...`
- tokens: `['T', 'UT', 'U', 'ĠN', 'UU', 'ĠND', 'ISO', 'ĠY', 'I', 'ĠNA', 'JA', 'ĠK', 'UA', 'ĠI', 'Y', 'O', 'ĠY', 'I', 'ĠNA', 'ĠJA', 'âĢ', 'Ļ', 'A', 'âĢ', 'Ļ', 'ĠMA', 'ĠÃ', 'ĳ', 'UU', 'ĠN', 'UU', 'ĠK', 'A', 'Â´', 'Ã', 'ģ', 'N', 'ĠNA', 'âĢ', 'Ļ'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 58 tokens, round-trip ✅
- ids: `[51, 1406, 52, 61825, 52, 452, 21894, 46, 816, 40, 21317, 45280, 735, 18258, 358, 57744, 816, 40, 21317, 54839, 529, 32, 529, 9917, 1717, 239, 87664, 61825, 52, 90078, 29211, 44801, 45, 21317, 529, 70514, 29211, 1899, 21571, 29211] ...`
- tokens: `['T', 'UT', 'U', ' NU', 'U', ' N', 'DIS', 'O', ' Y', 'I', ' NA', 'JA', ' K', 'UA', ' I', 'YO', ' Y', 'I', ' NA', ' JA', '’', 'A', '’', ' MA', ' �', '�', 'UU', ' NU', 'U', ' KA', '´', 'Á', 'N', ' NA', '’', ' TU', '´', 'UN', ' VA', '´'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…`

**GPT-4o / GPT-5.x (o200k_base)** — 53 tokens, round-trip ✅
- ids: `[51, 2260, 52, 478, 75833, 60390, 33410, 865, 40, 24259, 38347, 658, 26004, 357, 50872, 865, 40, 24259, 84944, 40039, 438, 12615, 96432, 75833, 478, 75833, 67936, 14737, 7711, 45, 24259, 438, 71310, 14737, 2926, 27721, 14737, 32, 10049, 40] ...`
- tokens: `['T', 'UT', 'U', ' N', 'UU', ' ND', 'ISO', ' Y', 'I', ' NA', 'JA', ' K', 'UA', ' I', 'YO', ' Y', 'I', ' NA', ' JA', '’A', '’', ' MA', ' Ñ', 'UU', ' N', 'UU', ' KA', '´', 'Á', 'N', ' NA', '’', ' TU', '´', 'UN', ' VA', '´', 'A', ' CH', 'I'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…`

**Gemma 4** — 52 tokens, round-trip ✅
- ids: `[236774, 2170, 236836, 646, 58565, 646, 24247, 236806, 895, 236777, 19674, 32698, 751, 23908, 564, 67032, 895, 236777, 19674, 48032, 236858, 236776, 236858, 7883, 211499, 58565, 646, 58565, 77878, 239111, 149097, 19674, 236858, 52263, 239111, 3743, 30578, 239111, 236776, 129765] ...`
- tokens: `['T', 'UT', 'U', '▁N', 'UU', '▁N', 'DIS', 'O', '▁Y', 'I', '▁NA', 'JA', '▁K', 'UA', '▁I', 'YO', '▁Y', 'I', '▁NA', '▁JA', '’', 'A', '’', '▁MA', '▁Ñ', 'UU', '▁N', 'UU', '▁KA', '´', 'ÁN', '▁NA', '’', '▁TU', '´', 'UN', '▁VA', '´', 'A', '▁CHI'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…`

**Meta Muse Glimmer** — 51 tokens, round-trip ✅
- ids: `[64, 2438, 65, 448, 54172, 52768, 28029, 939, 53, 24226, 38291, 590, 21150, 372, 123219, 939, 53, 24226, 65441, 30803, 524, 16140, 109721, 54172, 448, 54172, 76082, 23900, 110558, 24226, 524, 69559, 23900, 3092, 34585, 23900, 45, 126528, 524, 952] ...`
- tokens: `['T', 'UT', 'U', 'ĠN', 'UU', 'ĠND', 'ISO', 'ĠY', 'I', 'ĠNA', 'JA', 'ĠK', 'UA', 'ĠI', 'YO', 'ĠY', 'I', 'ĠNA', 'ĠJA', 'âĢĻA', 'âĢĻ', 'ĠMA', 'ĠÃĳ', 'UU', 'ĠN', 'UU', 'ĠKA', 'Â´', 'ÃģN', 'ĠNA', 'âĢĻ', 'ĠTU', 'Â´', 'UN', 'ĠVA', 'Â´', 'A', 'ĠCHI', 'âĢĻ', 'IN'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…`

**Mistral Large 3** — 45 tokens, round-trip ❌
- ids: `[1084, 5489, 8929, 1085, 20243, 48899, 1089, 3174, 1065, 1074, 26039, 1085, 33613, 45370, 1089, 3174, 1065, 71794, 126140, 1209, 1085, 8929, 1085, 35960, 1065, 1180, 1193, 1078, 100003, 1085, 1180, 8929, 15725, 1180, 66823, 3022, 1078, 1209, 6217, 4778] ...`
- tokens: `['T', 'UT', 'UN', 'U', 'UND', 'ISO', 'Y', 'IN', 'A', 'J', 'AK', 'U', 'AI', 'YO', 'Y', 'IN', 'A', 'JA', 'AMA', 'Ñ', 'U', 'UN', 'U', 'UK', 'A', '´', 'Á', 'N', 'NAT', 'U', '´', 'UN', 'VA', '´', 'ACH', 'II', 'N', 'Ñ', 'IV', 'IT'] ...`
- decoded: `TUTUNUUNDISOYINAJAKUAIYOYINAJAAMAÑUUNUUKA´ÁNNATU´UNVA´ACHIINÑIVITUUNNUUKU`

**Qwen3.8** — 54 tokens, round-trip ✅
- ids: `[51, 1333, 52, 58679, 52, 443, 20552, 46, 783, 40, 20036, 42711, 710, 17252, 353, 54749, 783, 40, 20036, 51937, 515, 32, 515, 9430, 1624, 239, 83574, 58679, 52, 85917, 27199, 195048, 20036, 515, 67064, 27199, 1797, 20263, 27199, 32] ...`
- tokens: `['T', 'UT', 'U', 'ĠNU', 'U', 'ĠN', 'DIS', 'O', 'ĠY', 'I', 'ĠNA', 'JA', 'ĠK', 'UA', 'ĠI', 'YO', 'ĠY', 'I', 'ĠNA', 'ĠJA', 'âĢĻ', 'A', 'âĢĻ', 'ĠMA', 'ĠÃ', 'ĳ', 'UU', 'ĠNU', 'U', 'ĠKA', 'Â´', 'ÃģN', 'ĠNA', 'âĢĻ', 'ĠTU', 'Â´', 'UN', 'ĠVA', 'Â´', 'A'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…`

**DeepSeek-V4-Flash** — 56 tokens, round-trip ✅
- ids: `[54, 4713, 55, 471, 74197, 46135, 39413, 894, 43, 23392, 49381, 657, 45502, 342, 114982, 894, 43, 23392, 42155, 442, 35, 442, 10899, 1067, 242, 74197, 471, 74197, 71801, 18636, 28064, 48, 23392, 442, 78374, 18636, 6901, 32766, 18636, 35] ...`
- tokens: `['T', 'UT', 'U', 'ĠN', 'UU', 'ĠND', 'ISO', 'ĠY', 'I', 'ĠNA', 'JA', 'ĠK', 'UA', 'ĠI', 'YO', 'ĠY', 'I', 'ĠNA', 'ĠJA', 'âĢĻ', 'A', 'âĢĻ', 'ĠMA', 'ĠÃ', 'ĳ', 'UU', 'ĠN', 'UU', 'ĠKA', 'Â´', 'Ãģ', 'N', 'ĠNA', 'âĢĻ', 'ĠTU', 'Â´', 'UN', 'ĠVA', 'Â´', 'A'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…`

**GLM-5.2** — 58 tokens, round-trip ✅
- ids: `[51, 1381, 52, 60300, 52, 451, 21154, 46, 809, 40, 20619, 43924, 730, 17756, 358, 56263, 809, 40, 20619, 53382, 527, 32, 527, 9714, 1683, 239, 85845, 60300, 52, 88242, 28014, 43451, 45, 20619, 527, 68901, 28014, 1861, 20855, 28014] ...`
- tokens: `['T', 'UT', 'U', 'ĠNU', 'U', 'ĠN', 'DIS', 'O', 'ĠY', 'I', 'ĠNA', 'JA', 'ĠK', 'UA', 'ĠI', 'YO', 'ĠY', 'I', 'ĠNA', 'ĠJA', 'âĢĻ', 'A', 'âĢĻ', 'ĠMA', 'ĠÃ', 'ĳ', 'UU', 'ĠNU', 'U', 'ĠKA', 'Â´', 'Ãģ', 'N', 'ĠNA', 'âĢĻ', 'ĠTU', 'Â´', 'UN', 'ĠVA', 'Â´'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…`

**Kimi K2.6** — 58 tokens, round-trip ✅
- ids: `[51, 2185, 52, 575, 94947, 71212, 46, 1141, 40, 33072, 63915, 1040, 25633, 374, 102421, 1141, 40, 33072, 123345, 553, 32, 553, 14854, 3648, 239, 94947, 575, 94947, 1040, 32, 36557, 77199, 45, 33072, 553, 104202, 36557, 2751, 35272, 36557] ...`
- tokens: `['T', 'UT', 'U', 'ĠN', 'UU', 'ĠNDIS', 'O', 'ĠY', 'I', 'ĠNA', 'JA', 'ĠK', 'UA', 'ĠI', 'YO', 'ĠY', 'I', 'ĠNA', 'ĠJA', 'âĢĻ', 'A', 'âĢĻ', 'ĠMA', 'ĠÃ', 'ĳ', 'UU', 'ĠN', 'UU', 'ĠK', 'A', 'Â´', 'Ãģ', 'N', 'ĠNA', 'âĢĻ', 'ĠTU', 'Â´', 'UN', 'ĠVA', 'Â´'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…`

**NLLB-200** — 53 tokens, round-trip ❌
- ids: `[12890, 49245, 118603, 248233, 108218, 109973, 198, 248101, 21190, 76232, 98, 68515, 117, 58863, 198, 248101, 21190, 79603, 3, 248085, 3, 29895, 10848, 128040, 118603, 248233, 57350, 77190, 249855, 248098, 21190, 3, 12890, 77190, 17340, 103014, 77190, 248085, 41984, 248101] ...`
- tokens: `['▁TU', 'TU', '▁NU', 'U', '▁ND', 'ISO', '▁Y', 'I', '▁NA', 'JA', '▁K', 'UA', '▁I', 'YO', '▁Y', 'I', '▁NA', '▁JA', '<unk>', 'A', '<unk>', '▁MA', '▁Ñ', 'UU', '▁NU', 'U', '▁KA', '▁́', 'Á', 'N', '▁NA', '<unk>', '▁TU', '▁́', 'UN', '▁VA', '▁́', 'A', '▁CH', 'I'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA<unk>A<unk> MA ÑUU NUU KA ́ÁN NA<unk> TU ́UN VA ́A CHI<unk>IN…`

**ByT5 (pure byte-level)** — 121 tokens, round-trip ✅
- ids: `[87, 88, 87, 88, 35, 81, 88, 88, 35, 81, 71, 76, 86, 82, 35, 92, 76, 35, 81, 68, 77, 68, 35, 78, 88, 68, 35, 76, 92, 82, 35, 92, 76, 35, 81, 68, 35, 77, 68, 229] ...`
- tokens: `['T', 'U', 'T', 'U', ' ', 'N', 'U', 'U', ' ', 'N', 'D', 'I', 'S', 'O', ' ', 'Y', 'I', ' ', 'N', 'A', 'J', 'A', ' ', 'K', 'U', 'A', ' ', 'I', 'Y', 'O', ' ', 'Y', 'I', ' ', 'N', 'A', ' ', 'J', 'A', 'â'] ...`
- decoded: `TUTU NUU NDISO YI NAJA KUA IYO YI NA JA’A’ MA ÑUU NUU KA´ÁN NA’ TU´UN VA´A CHI’IN ÑIVI’ TUUN’ NUU KU…`

---
### meh — Tu̱ꞌun káꞌánꞌ kájí

**Source text (first 100 chars):**
> IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…

**Tachiwin (ours)** — 35 tokens, round-trip ✅
- ids: `[322, 1544, 334, 295, 38496, 1258, 11577, 892, 3247, 22151, 1131, 1832, 2012, 620, 20843, 8774, 2235, 827, 57996, 4986, 2743, 892, 12412, 4473, 5182, 772, 1736, 3406, 2809, 323, 314, 15214, 1103, 6221, 1506]`
- tokens: `['I', 'Ãĳ', 'U', '.', 'Kan', 'uuĠ', 'stu', 'iĠj', 'inĠk', 'oto', 'iĠs', "Ã¡'", 'anĠk', "a'", 'in,Ġt', "u'unĠ", 'jin', "i'", "iĠtu'", 'unĠn', 'atu', 'iĠj', 'inĠnd', 'osoĠ', 'aĠiy', 'oĠn', 'uĠÃ±', 'ui', '.ĠU', 'J', 'A', '.ĠKu', 'uĠk', "i'i", 'âĢ¦']`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

**GPT-2** — 57 tokens, round-trip ✅
- ids: `[40, 127, 239, 52, 13, 42, 272, 12303, 336, 9019, 474, 259, 479, 2069, 72, 264, 6557, 6, 272, 38387, 6, 259, 11, 12777, 6, 403, 474, 5362, 6, 72, 12777, 6, 403, 34664, 9019, 474, 259, 299, 67, 28213] ...`
- tokens: `['I', 'Ã', 'ĳ', 'U', '.', 'K', 'an', 'uu', 'Ġst', 'ui', 'Ġj', 'in', 'Ġk', 'oto', 'i', 'Ġs', 'Ã¡', "'", 'an', 'Ġka', "'", 'in', ',', 'Ġtu', "'", 'un', 'Ġj', 'ini', "'", 'i', 'Ġtu', "'", 'un', 'Ġnat', 'ui', 'Ġj', 'in', 'Ġn', 'd', 'oso'] ...`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 48 tokens, round-trip ✅
- ids: `[40, 72454, 52, 11606, 276, 31172, 357, 2005, 503, 258, 597, 2117, 72, 274, 1995, 62595, 16909, 52152, 11, 9964, 22827, 503, 6729, 63650, 9964, 22827, 18050, 2005, 503, 258, 15953, 28246, 264, 602, 16417, 11148, 1717, 109, 2005, 13] ...`
- tokens: `['I', 'Ñ', 'U', '.K', 'an', 'uu', ' st', 'ui', ' j', 'in', ' k', 'oto', 'i', ' s', 'á', "'an", ' ka', "'in", ',', ' tu', "'un", ' j', 'ini', "'i", ' tu', "'un", ' nat', 'ui', ' j', 'in', ' nd', 'oso', ' a', ' i', 'yo', ' nu', ' �', '�', 'ui', '.'] ...`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

**GPT-4o / GPT-5.x (o200k_base)** — 43 tokens, round-trip ✅
- ids: `[40, 37820, 52, 14475, 5125, 84, 420, 1866, 46685, 372, 2448, 72, 79816, 37751, 1908, 17942, 11, 3334, 9788, 441, 2363, 25411, 3334, 9788, 12777, 1866, 46685, 5914, 12408, 261, 12209, 4120, 47973, 1866, 13, 601, 38347, 13, 658, 9084] ...`
- tokens: `['I', 'Ñ', 'U', '.K', 'anu', 'u', ' st', 'ui', ' jin', ' k', 'oto', 'i', ' sá', "'an", ' ka', "'in", ',', ' tu', "'un", ' j', 'ini', "'i", ' tu', "'un", ' nat', 'ui', ' jin', ' nd', 'oso', ' a', ' iyo', ' nu', ' ñ', 'ui', '.', ' U', 'JA', '.', ' K', 'uu'] ...`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

**Gemma 4** — 50 tokens, round-trip ✅
- ids: `[236777, 240643, 236836, 236761, 236855, 28137, 236756, 579, 2450, 46448, 620, 2241, 236747, 234694, 236789, 508, 5361, 236789, 495, 236764, 4379, 236789, 602, 673, 2818, 236789, 236747, 4379, 236789, 602, 2823, 2450, 46448, 19783, 13565, 496, 70739, 6713, 131079, 2450] ...`
- tokens: `['I', 'Ñ', 'U', '.', 'K', 'anu', 'u', '▁st', 'ui', '▁jin', '▁k', 'oto', 'i', '▁sá', "'", 'an', '▁ka', "'", 'in', ',', '▁tu', "'", 'un', '▁j', 'ini', "'", 'i', '▁tu', "'", 'un', '▁nat', 'ui', '▁jin', '▁nd', 'oso', '▁a', '▁iyo', '▁nu', '▁ñ', 'ui'] ...`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[53, 47377, 65, 14277, 270, 23046, 384, 1544, 42888, 383, 2831, 85, 268, 463, 55699, 5233, 14118, 24, 4370, 10722, 493, 2529, 38140, 4370, 10722, 16210, 1544, 42888, 13357, 14325, 262, 54360, 3884, 131440, 1544, 26, 574, 38291, 26, 590] ...`
- tokens: `['I', 'Ãĳ', 'U', '.K', 'an', 'uu', 'Ġst', 'ui', 'Ġjin', 'Ġk', 'oto', 'i', 'Ġs', 'Ã¡', "'an", 'Ġka', "'in", ',', 'Ġtu', "'un", 'Ġj', 'ini', "'i", 'Ġtu', "'un", 'Ġnat', 'ui', 'Ġjin', 'Ġnd', 'oso', 'Ġa', 'Ġiyo', 'Ġnu', 'ĠÃ±', 'ui', '.', 'ĠU', 'JA', '.', 'ĠK'] ...`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

**Mistral Large 3** — 40 tokens, round-trip ❌
- ids: `[1073, 1209, 1085, 20231, 26408, 1616, 1117, 2043, 2077, 5336, 1275, 1225, 1039, 26374, 7564, 1044, 17391, 4783, 1106, 3598, 1039, 3111, 4783, 1110, 8430, 2043, 1259, 1298, 12992, 2464, 11995, 1117, 1241, 2386, 25251, 71794, 20231, 1117, 18510, 34511]`
- tokens: `['I', 'Ñ', 'U', '.K', 'anu', 'ust', 'u', 'ij', 'ink', 'oto', 'is', 'á', "'", 'anka', "'in", ',', 'tu', "'un", 'j', 'ini', "'", 'itu', "'un", 'n', 'atu', 'ij', 'in', 'nd', 'oso', 'ai', 'yon', 'u', 'ñ', 'ui', '.U', 'JA', '.K', 'u', 'uki', "'i"]`
- decoded: `IÑU.Kanuustuijinkotoisá'anka'in,tu'unjini'itu'unnatuijinndosoaiyonuñui.UJA.Kuuki'i`

**Qwen3.8** — 46 tokens, round-trip ✅
- ids: `[40, 68933, 52, 11024, 276, 29088, 352, 1896, 157153, 580, 2004, 72, 274, 1886, 59421, 16017, 49333, 11, 9473, 21372, 492, 6383, 60443, 9473, 21372, 17064, 1896, 157153, 15124, 26273, 264, 585, 15560, 10589, 1624, 109, 1896, 13, 533, 42711] ...`
- tokens: `['I', 'Ãĳ', 'U', '.K', 'an', 'uu', 'Ġst', 'ui', 'Ġjin', 'Ġk', 'oto', 'i', 'Ġs', 'Ã¡', "'an", 'Ġka', "'in", ',', 'Ġtu', "'un", 'Ġj', 'ini', "'i", 'Ġtu', "'un", 'Ġnat', 'ui', 'Ġjin', 'Ġnd', 'oso', 'Ġa', 'Ġi', 'yo', 'Ġnu', 'ĠÃ', '±', 'ui', '.', 'ĠU', 'JA'] ...`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

**DeepSeek-V4-Flash** — 45 tokens, round-trip ✅
- ids: `[43, 76589, 55, 15101, 276, 34538, 370, 5016, 52757, 473, 7544, 75, 269, 973, 47533, 9806, 35072, 14, 9100, 20127, 597, 4981, 67394, 9100, 20127, 29817, 5016, 52757, 39350, 24303, 260, 1008, 14371, 12949, 110007, 5016, 16, 628, 49381, 16] ...`
- tokens: `['I', 'Ãĳ', 'U', '.K', 'an', 'uu', 'Ġst', 'ui', 'Ġjin', 'Ġk', 'oto', 'i', 'Ġs', 'Ã¡', "'an", 'Ġka', "'in", ',', 'Ġtu', "'un", 'Ġj', 'ini', "'i", 'Ġtu', "'un", 'Ġnat', 'ui', 'Ġjin', 'Ġnd', 'oso', 'Ġa', 'Ġi', 'yo', 'Ġnu', 'ĠÃ±', 'ui', '.', 'ĠU', 'JA', '.'] ...`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

**GLM-5.2** — 46 tokens, round-trip ✅
- ids: `[40, 70812, 52, 11347, 276, 29955, 357, 1963, 137543, 595, 2072, 72, 274, 1953, 61063, 16487, 50717, 11, 9760, 21997, 502, 6591, 62110, 9760, 21997, 17563, 1963, 137543, 15569, 27058, 264, 600, 16019, 10903, 1683, 109, 1963, 13, 547, 43924] ...`
- tokens: `['I', 'Ãĳ', 'U', '.K', 'an', 'uu', 'Ġst', 'ui', 'Ġjin', 'Ġk', 'oto', 'i', 'Ġs', 'Ã¡', "'an", 'Ġka', "'in", ',', 'Ġtu', "'un", 'Ġj', 'ini', "'i", 'Ġtu', "'un", 'Ġnat', 'ui', 'Ġjin', 'Ġnd', 'oso', 'Ġa', 'Ġi', 'yo', 'Ġnu', 'ĠÃ', '±', 'ui', '.', 'ĠU', 'JA'] ...`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

**Kimi K2.6** — 49 tokens, round-trip ✅
- ids: `[40, 127, 239, 52, 18085, 279, 46440, 400, 3281, 712, 259, 718, 5994, 72, 278, 3187, 95772, 12859, 85519, 11, 19977, 46723, 712, 6978, 90697, 19977, 46723, 5337, 3281, 712, 259, 19997, 43779, 261, 1032, 18009, 25181, 3648, 109, 3281] ...`
- tokens: `['I', 'Ã', 'ĳ', 'U', '.K', 'an', 'uu', 'Ġst', 'ui', 'Ġj', 'in', 'Ġk', 'oto', 'i', 'Ġs', 'Ã¡', "'an", 'Ġka', "'in", ',', 'Ġtu', "'un", 'Ġj', 'ini', "'i", 'Ġtu', "'un", 'Ġnat', 'ui', 'Ġj', 'in', 'Ġnd', 'oso', 'Ġa', 'Ġi', 'yo', 'Ġnu', 'ĠÃ', '±', 'ui'] ...`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

**NLLB-200** — 46 tokens, round-trip ❌
- ids: `[117, 249970, 248233, 248075, 65177, 1307, 3400, 248062, 6047, 73209, 248062, 20876, 248116, 4, 99, 248116, 12, 248079, 334, 248116, 24, 157910, 248116, 248062, 334, 248116, 24, 2473, 647, 6047, 490, 1673, 9, 2955, 713, 2407, 647, 248075, 261, 76232] ...`
- tokens: `['▁I', 'Ñ', 'U', '.', 'Kan', 'uu', '▁stu', 'i', '▁jin', '▁koto', 'i', '▁sá', "'", 'an', '▁ka', "'", 'in', ',', '▁tu', "'", 'un', '▁jini', "'", 'i', '▁tu', "'", 'un', '▁nat', 'ui', '▁jin', '▁nd', 'oso', '▁a', '▁iyo', '▁nu', '▁ñ', 'ui', '.', '▁U', 'JA'] ...`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

**ByT5 (pure byte-level)** — 106 tokens, round-trip ✅
- ids: `[76, 198, 148, 88, 49, 78, 100, 113, 120, 120, 35, 118, 119, 120, 108, 35, 109, 108, 113, 35, 110, 114, 119, 114, 108, 35, 118, 198, 164, 42, 100, 113, 35, 110, 100, 42, 108, 113, 47, 35] ...`
- tokens: `['I', 'Ã', '\x91', 'U', '.', 'K', 'a', 'n', 'u', 'u', ' ', 's', 't', 'u', 'i', ' ', 'j', 'i', 'n', ' ', 'k', 'o', 't', 'o', 'i', ' ', 's', 'Ã', '¡', "'", 'a', 'n', ' ', 'k', 'a', "'", 'i', 'n', ',', ' '] ...`
- decoded: `IÑU.Kanuu stui jin kotoi sá'an ka'in, tu'un jini'i tu'un natui jin ndoso a iyo nu ñui. UJA. Kuu ki'i…`

---
### mix — Sa'an Savi Snuviko, Sa'an savi

**Source text (first 100 chars):**
> NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…

**Tachiwin (ours)** — 45 tokens, round-trip ✅
- ids: `[327, 4832, 322, 2598, 11769, 2598, 328, 4835, 1018, 2271, 34034, 4487, 318, 577, 318, 1162, 11126, 1018, 20727, 1577, 334, 2707, 11126, 1022, 3241, 4835, 577, 328, 4487, 910, 736, 782, 10243, 367, 8823, 697, 40642, 772, 730, 3120] ...`
- tokens: `['N', 'IX', 'I', 'ĠK', 'UU', 'ĠK', 'O', 'TO', 'ĠN', 'AĠ', 'XI', 'ĠV', 'E', 'âĢĻ', 'E', 'ĠM', 'EE', 'ĠN', 'AĠT', 'AT', 'U', 'ĠY', 'EE', 'ĠT', 'UN', 'TO', 'âĢĻ', 'O', 'ĠV', 'eâĢĻ', 'eĠn', 'aĠk', 'utuâĢĻ', 'v', 'aĠnaĠn', 'ix', 'iĠkot', 'oĠn', 'aĠm', 'eeĠn'] ...`
- decoded: `NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…`

**GPT-2** — 57 tokens, round-trip ✅
- ids: `[45, 10426, 40, 509, 30100, 509, 26631, 11746, 30554, 569, 36, 447, 247, 36, 337, 6500, 11746, 309, 1404, 52, 575, 6500, 309, 4944, 10468, 447, 247, 46, 8016, 447, 247, 68, 12385, 479, 315, 84, 447, 247, 6862, 12385] ...`
- tokens: `['N', 'IX', 'I', 'ĠK', 'UU', 'ĠK', 'OTO', 'ĠNA', 'ĠXI', 'ĠV', 'E', 'âĢ', 'Ļ', 'E', 'ĠM', 'EE', 'ĠNA', 'ĠT', 'AT', 'U', 'ĠY', 'EE', 'ĠT', 'UN', 'TO', 'âĢ', 'Ļ', 'O', 'ĠVe', 'âĢ', 'Ļ', 'e', 'Ġna', 'Ġk', 'ut', 'u', 'âĢ', 'Ļ', 'va', 'Ġna'] ...`
- decoded: `NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 48 tokens, round-trip ✅
- ids: `[45, 5511, 40, 735, 87664, 735, 28285, 21317, 54343, 61988, 529, 36, 386, 7244, 21317, 350, 835, 52, 816, 7244, 350, 1899, 5319, 529, 46, 23404, 67870, 4415, 31699, 84, 529, 6723, 4415, 308, 953, 72, 597, 2117, 4415, 74443] ...`
- tokens: `['N', 'IX', 'I', ' K', 'UU', ' K', 'OTO', ' NA', ' XI', ' VE', '’', 'E', ' M', 'EE', ' NA', ' T', 'AT', 'U', ' Y', 'EE', ' T', 'UN', 'TO', '’', 'O', ' Ve', '’e', ' na', ' kut', 'u', '’', 'va', ' na', ' n', 'ix', 'i', ' k', 'oto', ' na', ' mee'] ...`
- decoded: `NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…`

**GPT-4o / GPT-5.x (o200k_base)** — 44 tokens, round-trip ✅
- ids: `[45, 8996, 40, 658, 75833, 658, 38417, 24259, 76535, 55343, 46668, 391, 10264, 24259, 353, 1228, 52, 865, 10264, 353, 2926, 5684, 72583, 17143, 17778, 898, 8910, 84, 438, 2873, 898, 297, 73360, 372, 2448, 898, 13977, 898, 1131, 81912] ...`
- tokens: `['N', 'IX', 'I', ' K', 'UU', ' K', 'OTO', ' NA', ' XI', ' VE', '’E', ' M', 'EE', ' NA', ' T', 'AT', 'U', ' Y', 'EE', ' T', 'UN', 'TO', '’O', ' Ve', '’e', ' na', ' kut', 'u', '’', 'va', ' na', ' n', 'ixi', ' k', 'oto', ' na', ' mee', ' na', '…', ' kuu'] ...`
- decoded: `NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…`

**Gemma 4** — 45 tokens, round-trip ✅
- ids: `[236797, 13399, 236777, 751, 58565, 751, 39039, 19674, 39429, 33697, 236858, 236788, 587, 10421, 19674, 138951, 236836, 895, 10421, 192181, 6257, 236858, 236806, 14602, 236858, 236744, 1784, 31400, 236756, 236858, 2919, 1784, 538, 188257, 620, 2241, 1784, 57234, 1784, 237064] ...`
- tokens: `['N', 'IX', 'I', '▁K', 'UU', '▁K', 'OTO', '▁NA', '▁XI', '▁VE', '’', 'E', '▁M', 'EE', '▁NA', '▁TAT', 'U', '▁Y', 'EE', '▁TUN', 'TO', '’', 'O', '▁Ve', '’', 'e', '▁na', '▁kut', 'u', '’', 'va', '▁na', '▁n', 'ixi', '▁k', 'oto', '▁na', '▁mee', '▁na', '…'] ...`
- decoded: `NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…`

**Meta Muse Glimmer** — 43 tokens, round-trip ✅
- ids: `[58, 7258, 53, 590, 54172, 590, 48431, 24226, 52945, 56114, 33429, 376, 6407, 24226, 350, 1068, 65, 939, 6407, 194268, 5118, 68414, 17633, 18094, 1181, 28515, 97, 524, 2773, 1181, 131717, 85, 383, 2831, 1181, 50016, 1181, 1456, 185120, 31501] ...`
- tokens: `['N', 'IX', 'I', 'ĠK', 'UU', 'ĠK', 'OTO', 'ĠNA', 'ĠXI', 'ĠVE', 'âĢĻE', 'ĠM', 'EE', 'ĠNA', 'ĠT', 'AT', 'U', 'ĠY', 'EE', 'ĠTUN', 'TO', 'âĢĻO', 'ĠVe', 'âĢĻe', 'Ġna', 'Ġkut', 'u', 'âĢĻ', 'va', 'Ġna', 'Ġnix', 'i', 'Ġk', 'oto', 'Ġna', 'Ġmee', 'Ġna', 'âĢ¦', 'Ġkuu', 'Ġnt'] ...`
- decoded: `NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…`

**Mistral Large 3** — 35 tokens, round-trip ❌
- ids: `[1078, 10445, 65015, 1085, 35960, 6918, 2918, 13339, 16568, 1069, 5180, 1069, 100003, 3313, 1085, 1089, 1069, 4321, 8929, 9197, 108230, 43407, 1489, 1341, 5786, 22900, 2111, 1552, 28319, 1509, 1262, 19179, 3458, 1489, 6724]`
- tokens: `['N', 'IX', 'IK', 'U', 'UK', 'OT', 'ON', 'AX', 'IVE', 'E', 'ME', 'E', 'NAT', 'AT', 'U', 'Y', 'E', 'ET', 'UN', 'TO', 'OV', 'een', 'ak', 'ut', 'uv', 'anan', 'ix', 'ik', 'oton', 'ame', 'en', 'aku', 'unt', 'ak', 'ani']`
- decoded: `NIXIKUUKOTONAXIVEEMEENATATUYEETUNTOOVeenakutuvananixikotonameenakuuntakani`

**Qwen3.8** — 48 tokens, round-trip ✅
- ids: `[45, 5228, 40, 710, 83574, 710, 26311, 20036, 51454, 58837, 515, 36, 380, 6878, 20036, 345, 802, 52, 783, 6878, 345, 1797, 5042, 515, 46, 21884, 64515, 4176, 29600, 84, 515, 6378, 4176, 307, 911, 72, 580, 2004, 4176, 70847] ...`
- tokens: `['N', 'IX', 'I', 'ĠK', 'UU', 'ĠK', 'OTO', 'ĠNA', 'ĠXI', 'ĠVE', 'âĢĻ', 'E', 'ĠM', 'EE', 'ĠNA', 'ĠT', 'AT', 'U', 'ĠY', 'EE', 'ĠT', 'UN', 'TO', 'âĢĻ', 'O', 'ĠVe', 'âĢĻe', 'Ġna', 'Ġkut', 'u', 'âĢĻ', 'va', 'Ġna', 'Ġn', 'ix', 'i', 'Ġk', 'oto', 'Ġna', 'Ġmee'] ...`
- decoded: `NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…`

**DeepSeek-V4-Flash** — 49 tokens, round-trip ✅
- ids: `[48, 14530, 43, 657, 74197, 657, 72260, 23392, 46931, 109621, 442, 39, 373, 6729, 23392, 330, 2063, 55, 894, 6729, 330, 6901, 6792, 442, 49, 14709, 442, 71, 3119, 473, 59979, 442, 5193, 3119, 313, 1423, 75, 473, 7544, 3119] ...`
- tokens: `['N', 'IX', 'I', 'ĠK', 'UU', 'ĠK', 'OTO', 'ĠNA', 'ĠXI', 'ĠVE', 'âĢĻ', 'E', 'ĠM', 'EE', 'ĠNA', 'ĠT', 'AT', 'U', 'ĠY', 'EE', 'ĠT', 'UN', 'TO', 'âĢĻ', 'O', 'ĠVe', 'âĢĻ', 'e', 'Ġna', 'Ġk', 'utu', 'âĢĻ', 'va', 'Ġna', 'Ġn', 'ix', 'i', 'Ġk', 'oto', 'Ġna'] ...`
- decoded: `NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…`

**GLM-5.2** — 48 tokens, round-trip ✅
- ids: `[45, 5396, 40, 730, 85845, 730, 27097, 20619, 52889, 60462, 527, 36, 386, 7099, 20619, 350, 828, 52, 809, 7099, 350, 1861, 5207, 527, 46, 22525, 66284, 4317, 30479, 84, 527, 6586, 4317, 308, 941, 72, 595, 2072, 4317, 72774] ...`
- tokens: `['N', 'IX', 'I', 'ĠK', 'UU', 'ĠK', 'OTO', 'ĠNA', 'ĠXI', 'ĠVE', 'âĢĻ', 'E', 'ĠM', 'EE', 'ĠNA', 'ĠT', 'AT', 'U', 'ĠY', 'EE', 'ĠT', 'UN', 'TO', 'âĢĻ', 'O', 'ĠVe', 'âĢĻe', 'Ġna', 'Ġkut', 'u', 'âĢĻ', 'va', 'Ġna', 'Ġn', 'ix', 'i', 'Ġk', 'oto', 'Ġna', 'Ġmee'] ...`
- decoded: `NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…`

**Kimi K2.6** — 49 tokens, round-trip ✅
- ids: `[45, 4869, 40, 1040, 94947, 1040, 52251, 33072, 85022, 122284, 553, 36, 456, 10152, 33072, 377, 1192, 52, 1141, 10152, 377, 2751, 5355, 553, 46, 38401, 553, 68, 7915, 718, 106194, 553, 9459, 7915, 326, 117147, 718, 5994, 7915, 1019] ...`
- tokens: `['N', 'IX', 'I', 'ĠK', 'UU', 'ĠK', 'OTO', 'ĠNA', 'ĠXI', 'ĠVE', 'âĢĻ', 'E', 'ĠM', 'EE', 'ĠNA', 'ĠT', 'AT', 'U', 'ĠY', 'EE', 'ĠT', 'UN', 'TO', 'âĢĻ', 'O', 'ĠVe', 'âĢĻ', 'e', 'Ġna', 'Ġk', 'utu', 'âĢĻ', 'va', 'Ġna', 'Ġn', 'ixi', 'Ġk', 'oto', 'Ġna', 'Ġme'] ...`
- decoded: `NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…`

**NLLB-200** — 44 tokens, round-trip ❌
- ids: `[84, 36174, 248101, 74644, 248233, 95609, 15241, 21190, 104375, 165692, 3, 248100, 72, 57767, 21190, 109, 43, 248233, 198, 57767, 12890, 248098, 15241, 3, 248199, 6133, 3, 248061, 62, 11718, 3, 226, 62, 158, 1678, 73209, 62, 11875, 62, 284] ...`
- tokens: `['▁N', 'IX', 'I', '▁KU', 'U', '▁KO', 'TO', '▁NA', '▁XI', '▁VE', '<unk>', 'E', '▁M', 'EE', '▁NA', '▁T', 'AT', 'U', '▁Y', 'EE', '▁TU', 'N', 'TO', '<unk>', 'O', '▁Ve', '<unk>', 'e', '▁na', '▁kutu', '<unk>', 'va', '▁na', '▁ni', 'xi', '▁koto', '▁na', '▁mee', '▁na', '...'] ...`
- decoded: `NIXI KUU KOTO NA XI VE<unk>E MEE NA TATU YEE TUNTO<unk>O Ve<unk>e na kutu<unk>va na nixi koto na mee…`

**ByT5 (pure byte-level)** — 113 tokens, round-trip ✅
- ids: `[81, 76, 91, 76, 35, 78, 88, 88, 35, 78, 82, 87, 82, 35, 81, 68, 35, 91, 76, 35, 89, 72, 229, 131, 156, 72, 35, 80, 72, 72, 35, 81, 68, 35, 87, 68, 87, 88, 35, 92] ...`
- tokens: `['N', 'I', 'X', 'I', ' ', 'K', 'U', 'U', ' ', 'K', 'O', 'T', 'O', ' ', 'N', 'A', ' ', 'X', 'I', ' ', 'V', 'E', 'â', '\x80', '\x99', 'E', ' ', 'M', 'E', 'E', ' ', 'N', 'A', ' ', 'T', 'A', 'T', 'U', ' ', 'Y'] ...`
- decoded: `NIXI KUU KOTO NA XI VE’E MEE NA TATU YEE TUNTO’O Ve’e na kutu’va na nixi koto na mee na… kuu ntakani…`

---
### xtn — Saꞌan savi

**Source text (first 100 chars):**
> TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…

**Tachiwin (ours)** — 41 tokens, round-trip ✅
- ids: `[333, 327, 56921, 1923, 3241, 1022, 4232, 26146, 334, 1241, 1517, 1022, 11159, 314, 31526, 1538, 2373, 3419, 587, 3302, 982, 1060, 32317, 1072, 611, 29057, 6102, 892, 782, 1547, 6102, 750, 3065, 33148, 1819, 552, 6102, 700, 782, 1017] ...`
- tokens: `['T', 'N', 'UĠ', 'âĢĻĠ', 'UN', 'ĠT', 'IV', 'AâĢĻ', 'U', 'ĠJ', 'IN', 'ĠT', 'IK', 'A', 'ĠInĠ', 'ki', 'viĠ', 'yuk', 'anĠ', 'nik', 'eeĠ', 'tiv', 'aâĢĻa', 'uĠj', 'aĠn', 'tuku', '-t', 'iĠj', 'aĠk', 'aa', '-t', 'iĠt', 'eĠÃ±', 'atuuĠn', 'iâĢĻ', 'in', '-t', 'iĠn', 'aĠk', 'iti'] ...`
- decoded: `TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…`

**GPT-2** — 57 tokens, round-trip ✅
- ids: `[46559, 52, 564, 247, 4725, 309, 3824, 32, 447, 247, 52, 449, 1268, 309, 18694, 32, 554, 479, 452, 72, 331, 2724, 272, 299, 522, 68, 256, 12151, 447, 247, 559, 45091, 299, 83, 33263, 12, 20259, 45091, 479, 7252] ...`
- tokens: `['TN', 'U', 'ĠâĢ', 'Ļ', 'ĠUN', 'ĠT', 'IV', 'A', 'âĢ', 'Ļ', 'U', 'ĠJ', 'IN', 'ĠT', 'IK', 'A', 'ĠIn', 'Ġk', 'iv', 'i', 'Ġy', 'uk', 'an', 'Ġn', 'ike', 'e', 'Ġt', 'iva', 'âĢ', 'Ļ', 'au', 'Ġja', 'Ġn', 't', 'uku', '-', 'ti', 'Ġja', 'Ġk', 'aa'] ...`
- decoded: `TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 46 tokens, round-trip ✅
- ids: `[51, 4013, 18217, 6781, 350, 92440, 529, 52, 622, 691, 39237, 27542, 763, 597, 33920, 379, 28824, 91714, 68, 259, 10126, 529, 2933, 12203, 32512, 36834, 2442, 72, 12203, 597, 5418, 2442, 72, 1028, 1717, 109, 266, 31172, 13080, 64623] ...`
- tokens: `['T', 'NU', ' ’', ' UN', ' T', 'IVA', '’', 'U', ' J', 'IN', ' TI', 'KA', ' In', ' k', 'ivi', ' y', 'ukan', ' nike', 'e', ' t', 'iva', '’', 'au', ' ja', ' nt', 'uku', '-t', 'i', ' ja', ' k', 'aa', '-t', 'i', ' te', ' �', '�', 'at', 'uu', ' ni', '’in'] ...`
- decoded: `TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…`

**GPT-4o / GPT-5.x (o200k_base)** — 38 tokens, round-trip ✅
- ids: `[51, 7721, 9556, 9014, 353, 66981, 93092, 643, 965, 353, 120618, 730, 372, 14709, 342, 12737, 120483, 68, 117485, 61371, 3165, 7646, 13673, 178416, 3165, 139649, 178416, 729, 47973, 5136, 84, 2565, 15276, 178416, 898, 372, 3889, 1131]`
- tokens: `['T', 'NU', ' ’', ' UN', ' T', 'IVA', '’U', ' J', 'IN', ' T', 'IKA', ' In', ' k', 'ivi', ' y', 'ukan', ' nike', 'e', ' tiva', '’au', ' ja', ' nt', 'uku', '-ti', ' ja', ' kaa', '-ti', ' te', ' ñ', 'atu', 'u', ' ni', '’in', '-ti', ' na', ' k', 'iti', '…']`
- decoded: `TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…`

**Gemma 4** — 45 tokens, round-trip ✅
- ids: `[236774, 39951, 14679, 7866, 558, 92351, 236858, 236836, 730, 1204, 558, 148995, 799, 620, 14930, 570, 9950, 56984, 236744, 494, 4725, 236858, 826, 4828, 50966, 21860, 236772, 3916, 4828, 167742, 236772, 3916, 926, 131079, 10191, 236756, 4962, 236858, 495, 236772] ...`
- tokens: `['T', 'NU', '▁’', '▁UN', '▁T', 'IVA', '’', 'U', '▁J', 'IN', '▁T', 'IKA', '▁In', '▁k', 'ivi', '▁y', 'ukan', '▁nike', 'e', '▁t', 'iva', '’', 'au', '▁ja', '▁nt', 'uku', '-', 'ti', '▁ja', '▁kaa', '-', 'ti', '▁te', '▁ñ', 'atu', 'u', '▁ni', '’', 'in', '-'] ...`
- decoded: `TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…`

**Meta Muse Glimmer** — 41 tokens, round-trip ✅
- ids: `[64, 21888, 15171, 9330, 350, 57598, 98498, 605, 952, 350, 131709, 608, 383, 11627, 386, 6858, 307, 1411, 81, 260, 4916, 75672, 4088, 31501, 22392, 132611, 4088, 5233, 77, 132611, 787, 131440, 8126, 97, 5737, 11291, 132611, 1181, 383, 4674] ...`
- tokens: `['T', 'NU', 'ĠâĢĻ', 'ĠUN', 'ĠT', 'IVA', 'âĢĻU', 'ĠJ', 'IN', 'ĠT', 'IKA', 'ĠIn', 'Ġk', 'ivi', 'Ġy', 'ukan', 'Ġn', 'ike', 'e', 'Ġt', 'iva', 'âĢĻau', 'Ġja', 'Ġnt', 'uku', '-ti', 'Ġja', 'Ġka', 'a', '-ti', 'Ġte', 'ĠÃ±', 'atu', 'u', 'Ġni', 'âĢĻin', '-ti', 'Ġna', 'Ġk', 'iti'] ...`
- decoded: `TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…`

**Mistral Large 3** — 35 tokens, round-trip ❌
- ids: `[1084, 44113, 24014, 6217, 117778, 1074, 18320, 1073, 39711, 1785, 1107, 1354, 5077, 2699, 1980, 2150, 1304, 5625, 1786, 1106, 1450, 28458, 2848, 2043, 10100, 1097, 2848, 1752, 1241, 8430, 8472, 1259, 2848, 69089, 6770]`
- tokens: `['T', 'NU', 'UNT', 'IV', 'AU', 'J', 'INT', 'I', 'KA', 'In', 'k', 'iv', 'iy', 'uk', 'ann', 'ike', 'et', 'iva', 'au', 'j', 'ant', 'uku', '-t', 'ij', 'aka', 'a', '-t', 'ite', 'ñ', 'atu', 'uni', 'in', '-t', 'inak', 'iti']`
- decoded: `TNUUNTIVAUJINTIKAInkiviyukannikeetivaaujantuku-tijakaa-titeñatuuniin-tinakiti`

**Qwen3.8** — 46 tokens, round-trip ✅
- ids: `[51, 3794, 17216, 6434, 345, 88195, 515, 52, 604, 669, 36876, 25599, 733, 580, 31732, 374, 26826, 87497, 68, 259, 9630, 515, 2770, 11598, 30379, 34549, 2308, 72, 11598, 580, 5137, 2308, 72, 979, 1624, 109, 266, 29088, 12421, 61377] ...`
- tokens: `['T', 'NU', 'ĠâĢĻ', 'ĠUN', 'ĠT', 'IVA', 'âĢĻ', 'U', 'ĠJ', 'IN', 'ĠTI', 'KA', 'ĠIn', 'Ġk', 'ivi', 'Ġy', 'ukan', 'Ġnike', 'e', 'Ġt', 'iva', 'âĢĻ', 'au', 'Ġja', 'Ġnt', 'uku', '-t', 'i', 'Ġja', 'Ġk', 'aa', '-t', 'i', 'Ġte', 'ĠÃ', '±', 'at', 'uu', 'Ġni', 'âĢĻin'] ...`
- decoded: `TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…`

**DeepSeek-V4-Flash** — 48 tokens, round-trip ✅
- ids: `[54, 30294, 13399, 9167, 330, 121979, 442, 55, 552, 1922, 330, 27976, 35, 660, 473, 18463, 383, 14137, 313, 1040, 71, 259, 7197, 442, 1751, 9739, 86578, 29739, 2364, 75, 9739, 473, 7478, 2364, 75, 823, 110007, 10599, 87, 6157] ...`
- tokens: `['T', 'NU', 'ĠâĢĻ', 'ĠUN', 'ĠT', 'IVA', 'âĢĻ', 'U', 'ĠJ', 'IN', 'ĠT', 'IK', 'A', 'ĠIn', 'Ġk', 'ivi', 'Ġy', 'ukan', 'Ġn', 'ike', 'e', 'Ġt', 'iva', 'âĢĻ', 'au', 'Ġja', 'Ġnt', 'uku', '-t', 'i', 'Ġja', 'Ġk', 'aa', '-t', 'i', 'Ġte', 'ĠÃ±', 'atu', 'u', 'Ġni'] ...`
- decoded: `TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…`

**GLM-5.2** — 46 tokens, round-trip ✅
- ids: `[51, 3926, 17718, 6643, 350, 90578, 527, 52, 619, 687, 37936, 26359, 758, 595, 32666, 379, 27631, 89865, 68, 259, 9919, 527, 2863, 11931, 31281, 35555, 2385, 72, 11931, 595, 5305, 2385, 72, 1013, 1683, 109, 266, 29955, 12782, 63070] ...`
- tokens: `['T', 'NU', 'ĠâĢĻ', 'ĠUN', 'ĠT', 'IVA', 'âĢĻ', 'U', 'ĠJ', 'IN', 'ĠTI', 'KA', 'ĠIn', 'Ġk', 'ivi', 'Ġy', 'ukan', 'Ġnike', 'e', 'Ġt', 'iva', 'âĢĻ', 'au', 'Ġja', 'Ġnt', 'uku', '-t', 'i', 'Ġja', 'Ġk', 'aa', '-t', 'i', 'Ġte', 'ĠÃ', '±', 'at', 'uu', 'Ġni', 'âĢĻin'] ...`
- decoded: `TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…`

**Kimi K2.6** — 49 tokens, round-trip ✅
- ids: `[51, 5659, 29354, 11017, 377, 9590, 32, 553, 52, 901, 890, 377, 39122, 32, 994, 718, 47009, 364, 44707, 149769, 68, 258, 20306, 553, 1187, 17001, 47598, 60620, 2549, 72, 17001, 718, 7028, 2549, 72, 1294, 3648, 109, 42431, 84] ...`
- tokens: `['T', 'NU', 'ĠâĢĻ', 'ĠUN', 'ĠT', 'IV', 'A', 'âĢĻ', 'U', 'ĠJ', 'IN', 'ĠT', 'IK', 'A', 'ĠIn', 'Ġk', 'ivi', 'Ġy', 'ukan', 'Ġnike', 'e', 'Ġt', 'iva', 'âĢĻ', 'au', 'Ġja', 'Ġnt', 'uku', '-t', 'i', 'Ġja', 'Ġk', 'aa', '-t', 'i', 'Ġte', 'ĠÃ', '±', 'atu', 'u'] ...`
- decoded: `TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…`

**NLLB-200** — 44 tokens, round-trip ❌
- ids: `[109, 65156, 248059, 3, 16297, 109, 235976, 3, 248233, 156, 44, 75659, 22217, 717, 337, 356, 35, 1861, 5, 1275, 248061, 28008, 3, 2843, 423, 1006, 1101, 248105, 54, 423, 12750, 248105, 54, 172, 2407, 151013, 158, 3, 12, 248105] ...`
- tokens: `['▁T', 'NU', '▁', '<unk>', '▁UN', '▁T', 'IVA', '<unk>', 'U', '▁J', 'IN', '▁TI', 'KA', '▁In', '▁ki', 'vi', '▁y', 'ukan', '▁n', 'ike', 'e', '▁tiva', '<unk>', 'au', '▁ja', '▁nt', 'uku', '-', 'ti', '▁ja', '▁kaa', '-', 'ti', '▁te', '▁ñ', 'atuu', '▁ni', '<unk>', 'in', '-'] ...`
- decoded: `TNU <unk> UN TIVA<unk>U JIN TIKA In kivi yukan nikee tiva<unk>au ja ntuku-ti ja kaa-ti te ñatuu ni<u…`

**ByT5 (pure byte-level)** — 112 tokens, round-trip ✅
- ids: `[87, 81, 88, 35, 229, 131, 156, 35, 88, 81, 35, 87, 76, 89, 68, 229, 131, 156, 88, 35, 77, 76, 81, 35, 87, 76, 78, 68, 35, 76, 113, 35, 110, 108, 121, 108, 35, 124, 120, 110] ...`
- tokens: `['T', 'N', 'U', ' ', 'â', '\x80', '\x99', ' ', 'U', 'N', ' ', 'T', 'I', 'V', 'A', 'â', '\x80', '\x99', 'U', ' ', 'J', 'I', 'N', ' ', 'T', 'I', 'K', 'A', ' ', 'I', 'n', ' ', 'k', 'i', 'v', 'i', ' ', 'y', 'u', 'k'] ...`
- decoded: `TNU ’ UN TIVA’U JIN TIKA In kivi yukan nikee tiva’au ja ntuku-ti ja kaa-ti te ñatuu ni’in-ti na kiti…`

---
### mks — Tu̱hun ndáhví

**Source text (first 100 chars):**
> Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…

**Tachiwin (ours)** — 37 tokens, round-trip ✅
- ids: `[327, 356, 978, 2718, 677, 1493, 3179, 607, 3987, 354, 19492, 672, 1395, 324, 3241, 19645, 11126, 59795, 1022, 52856, 9042, 48848, 4314, 541, 45487, 30535, 611, 964, 4676, 2934, 1544, 25167, 314, 19741, 59795, 1022, 38085]`
- tokens: `['N', 'k', 'oy', 'oĠr', 'a,Ġ', 'uv', 'iĠsi', 'ent', 'uĠku', 'i', 'aĠraĠm', 'ant', 'yaĠ', 'K', 'UN', 'TY', 'EE', 'ĠNI', 'ĠT', 'aĠnÃ¬', 'yaâĢĻ', 'aĠÃ±aĠt', 'aÃł', 'nĠ', 'vity', 'iĠraĠts', 'aĠn', 'ta', 'Ãłn', '...Ġ', 'Ãĳ', 'AĠS', 'A', 'âĢĻA', 'ĠNI', 'ĠT', 'aâĢ¦']`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…`

**GPT-2** — 57 tokens, round-trip ✅
- ids: `[45, 74, 726, 78, 2179, 11, 334, 8903, 264, 1153, 84, 479, 84, 544, 2179, 24818, 3972, 509, 4944, 9936, 6500, 24947, 11940, 299, 127, 105, 3972, 447, 247, 64, 6184, 109, 64, 20486, 24247, 77, 410, 414, 72, 2179] ...`
- tokens: `['N', 'k', 'oy', 'o', 'Ġra', ',', 'Ġu', 'vi', 'Ġs', 'ient', 'u', 'Ġk', 'u', 'ia', 'Ġra', 'Ġmant', 'ya', 'ĠK', 'UN', 'TY', 'EE', 'ĠNI', 'ĠTa', 'Ġn', 'Ã', '¬', 'ya', 'âĢ', 'Ļ', 'a', 'ĠÃ', '±', 'a', 'Ġta', 'Ãł', 'n', 'Ġv', 'ity', 'i', 'Ġra'] ...`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 49 tokens, round-trip ✅
- ids: `[45, 74, 53478, 15473, 11, 577, 10176, 274, 1188, 84, 37700, 689, 15473, 26976, 7911, 735, 1899, 22875, 7244, 42601, 24172, 308, 24439, 7911, 40753, 1717, 109, 64, 9637, 89702, 348, 488, 72, 15473, 259, 9258, 308, 2629, 89702, 1131] ...`
- tokens: `['N', 'k', 'oyo', ' ra', ',', ' u', 'vi', ' s', 'ient', 'u', ' ku', 'ia', ' ra', ' mant', 'ya', ' K', 'UN', 'TY', 'EE', ' NI', ' Ta', ' n', 'ì', 'ya', '’a', ' �', '�', 'a', ' ta', 'àn', ' v', 'ity', 'i', ' ra', ' t', 'sa', ' n', 'ta', 'àn', '...'] ...`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…`

**GPT-4o / GPT-5.x (o200k_base)** — 43 tokens, round-trip ✅
- ids: `[98095, 29022, 4409, 11, 337, 4627, 265, 773, 84, 2556, 535, 4409, 15384, 2090, 658, 21078, 56, 10264, 48630, 13671, 297, 3790, 2090, 11401, 47973, 64, 2868, 16750, 323, 536, 72, 4409, 16992, 52029, 16750, 1008, 96432, 32, 19609, 40039] ...`
- tokens: `['Nk', 'oyo', ' ra', ',', ' u', 'vi', ' s', 'ient', 'u', ' ku', 'ia', ' ra', ' mant', 'ya', ' K', 'UNT', 'Y', 'EE', ' NI', ' Ta', ' n', 'ì', 'ya', '’a', ' ñ', 'a', ' ta', 'àn', ' v', 'ity', 'i', ' ra', ' tsa', ' nta', 'àn', '...', ' Ñ', 'A', ' SA', '’A'] ...`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…`

**Gemma 4** — 44 tokens, round-trip ✅
- ids: `[216543, 82437, 1459, 236764, 559, 4176, 184536, 236756, 10115, 722, 1459, 12806, 2373, 751, 16534, 236874, 10421, 32426, 13872, 538, 237241, 2373, 236858, 236746, 236743, 10560, 5787, 10519, 566, 665, 236747, 1459, 168531, 127452, 10519, 1390, 236743, 207543, 15850, 236858] ...`
- tokens: `['Nk', 'oyo', '▁ra', ',', '▁u', 'vi', '▁sient', 'u', '▁ku', 'ia', '▁ra', '▁mant', 'ya', '▁K', 'UNT', 'Y', 'EE', '▁NI', '▁Ta', '▁n', 'ì', 'ya', '’', 'a', '▁', 'ña', '▁ta', 'àn', '▁v', 'ity', 'i', '▁ra', '▁tsa', '▁nta', 'àn', '...', '▁', 'ÑA', '▁SA', '’'] ...`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[58, 87, 93631, 1288, 24, 1093, 5028, 268, 735, 97, 9170, 501, 1288, 11298, 3780, 590, 13513, 69, 6407, 74186, 16383, 307, 2077, 3780, 14258, 131440, 77, 4832, 5431, 326, 520, 85, 1288, 78963, 53997, 5431, 1043, 109721, 45, 20022] ...`
- tokens: `['N', 'k', 'oyo', 'Ġra', ',', 'Ġu', 'vi', 'Ġs', 'ient', 'u', 'Ġku', 'ia', 'Ġra', 'Ġmant', 'ya', 'ĠK', 'UNT', 'Y', 'EE', 'ĠNI', 'ĠTa', 'Ġn', 'Ã¬', 'ya', 'âĢĻa', 'ĠÃ±', 'a', 'Ġta', 'Ãłn', 'Ġv', 'ity', 'i', 'Ġra', 'Ġtsa', 'Ġnta', 'Ãłn', '...', 'ĠÃĳ', 'A', 'ĠSA'] ...`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…`

**Mistral Large 3** — 38 tokens, round-trip ❌
- ids: `[1078, 1107, 2340, 3682, 79647, 4888, 1687, 2699, 2386, 11008, 1450, 4263, 1075, 24014, 1089, 1069, 4456, 4778, 1271, 1236, 4263, 1097, 1241, 1633, 1224, 1110, 69669, 1378, 2476, 6210, 1224, 1110, 2880, 1209, 113299, 5010, 4778, 1097]`
- tokens: `['N', 'k', 'oy', 'ora', ',u', 'vis', 'ient', 'uk', 'ui', 'aram', 'ant', 'ya', 'K', 'UNT', 'Y', 'E', 'EN', 'IT', 'an', 'ì', 'ya', 'a', 'ñ', 'ata', 'à', 'n', 'vity', 'ir', 'ats', 'anta', 'à', 'n', '...', 'Ñ', 'ASA', 'AN', 'IT', 'a']`
- decoded: `Nkoyora,uvisientukuiaramantyaKUNTYEENITanìyaañataànvityiratsantaàn...ÑASAANITa`

**Qwen3.8** — 49 tokens, round-trip ✅
- ids: `[45, 74, 50618, 14681, 11, 560, 9676, 274, 1128, 84, 35390, 667, 14681, 25063, 7509, 710, 1797, 21414, 6878, 40127, 22567, 307, 22796, 7509, 38341, 1624, 109, 64, 9171, 85552, 343, 477, 72, 14681, 259, 8808, 307, 2481, 85552, 1076] ...`
- tokens: `['N', 'k', 'oyo', 'Ġra', ',', 'Ġu', 'vi', 'Ġs', 'ient', 'u', 'Ġku', 'ia', 'Ġra', 'Ġmant', 'ya', 'ĠK', 'UN', 'TY', 'EE', 'ĠNI', 'ĠTa', 'Ġn', 'Ã¬', 'ya', 'âĢĻa', 'ĠÃ', '±', 'a', 'Ġta', 'Ãłn', 'Ġv', 'ity', 'i', 'Ġra', 'Ġt', 'sa', 'Ġn', 'ta', 'Ãłn', '...'] ...`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…`

**DeepSeek-V4-Flash** — 49 tokens, round-trip ✅
- ids: `[48, 77, 62302, 1163, 14, 549, 7372, 269, 1286, 87, 25079, 601, 1163, 20073, 4789, 657, 25642, 59, 6729, 67726, 19282, 313, 10910, 4789, 442, 67, 110007, 67, 7875, 36931, 374, 481, 75, 1163, 259, 12872, 313, 2568, 36931, 1613] ...`
- tokens: `['N', 'k', 'oyo', 'Ġra', ',', 'Ġu', 'vi', 'Ġs', 'ient', 'u', 'Ġku', 'ia', 'Ġra', 'Ġmant', 'ya', 'ĠK', 'UNT', 'Y', 'EE', 'ĠNI', 'ĠTa', 'Ġn', 'Ã¬', 'ya', 'âĢĻ', 'a', 'ĠÃ±', 'a', 'Ġta', 'Ãłn', 'Ġv', 'ity', 'i', 'Ġra', 'Ġt', 'sa', 'Ġn', 'ta', 'Ãłn', '...'] ...`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…`

**GLM-5.2** — 49 tokens, round-trip ✅
- ids: `[45, 74, 52034, 15110, 11, 575, 9966, 274, 1167, 84, 36412, 685, 15110, 25808, 7755, 730, 1861, 22043, 7099, 41266, 23228, 308, 23466, 7755, 39438, 1683, 109, 64, 9446, 87870, 348, 487, 72, 15110, 259, 9078, 308, 2565, 87870, 1112] ...`
- tokens: `['N', 'k', 'oyo', 'Ġra', ',', 'Ġu', 'vi', 'Ġs', 'ient', 'u', 'Ġku', 'ia', 'Ġra', 'Ġmant', 'ya', 'ĠK', 'UN', 'TY', 'EE', 'ĠNI', 'ĠTa', 'Ġn', 'Ã¬', 'ya', 'âĢĻa', 'ĠÃ', '±', 'a', 'Ġta', 'Ãłn', 'Ġv', 'ity', 'i', 'Ġra', 'Ġt', 'sa', 'Ġn', 'ta', 'Ãłn', '...'] ...`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…`

**Kimi K2.6** — 48 tokens, round-trip ✅
- ids: `[156690, 88334, 5011, 11, 389, 14691, 278, 1256, 84, 33843, 985, 5011, 49879, 8903, 1040, 2751, 37598, 10152, 90123, 33223, 326, 25153, 8903, 161537, 3648, 109, 64, 17653, 99735, 437, 589, 72, 5011, 258, 12140, 326, 4458, 99735, 1614, 3648] ...`
- tokens: `['Nk', 'oyo', 'Ġra', ',', 'Ġu', 'vi', 'Ġs', 'ient', 'u', 'Ġku', 'ia', 'Ġra', 'Ġmant', 'ya', 'ĠK', 'UN', 'TY', 'EE', 'ĠNI', 'ĠTa', 'Ġn', 'Ã¬', 'ya', 'âĢĻa', 'ĠÃ', '±', 'a', 'Ġta', 'Ãłn', 'Ġv', 'ity', 'i', 'Ġra', 'Ġt', 'sa', 'Ġn', 'ta', 'Ãłn', '...', 'ĠÃ'] ...`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…`

**NLLB-200** — 41 tokens, round-trip ❌
- ids: `[84, 353, 252, 409, 248079, 32079, 219, 3446, 72299, 409, 6487, 115, 98, 17340, 248102, 248219, 57767, 81216, 1700, 23114, 115, 3, 248060, 18195, 133, 2001, 3684, 486, 409, 2499, 10008, 2001, 284, 10848, 248085, 26262, 3, 248085, 81216, 1700] ...`
- tokens: `['▁N', 'ko', 'yo', '▁ra', ',', '▁uvi', '▁si', 'entu', '▁kuia', '▁ra', '▁mant', 'ya', '▁K', 'UN', 'T', 'Y', 'EE', '▁NI', '▁Ta', '▁nì', 'ya', '<unk>', 'a', '▁ña', '▁ta', 'àn', '▁vit', 'yi', '▁ra', '▁tsa', '▁nta', 'àn', '...', '▁Ñ', 'A', '▁SA', '<unk>', 'A', '▁NI', '▁Ta'] ...`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya<unk>a ña taàn vityi ra tsa ntaàn... ÑA SA<unk…`

**ByT5 (pure byte-level)** — 112 tokens, round-trip ✅
- ids: `[81, 110, 114, 124, 114, 35, 117, 100, 47, 35, 120, 121, 108, 35, 118, 108, 104, 113, 119, 120, 35, 110, 120, 108, 100, 35, 117, 100, 35, 112, 100, 113, 119, 124, 100, 35, 78, 88, 81, 87] ...`
- tokens: `['N', 'k', 'o', 'y', 'o', ' ', 'r', 'a', ',', ' ', 'u', 'v', 'i', ' ', 's', 'i', 'e', 'n', 't', 'u', ' ', 'k', 'u', 'i', 'a', ' ', 'r', 'a', ' ', 'm', 'a', 'n', 't', 'y', 'a', ' ', 'K', 'U', 'N', 'T'] ...`
- decoded: `Nkoyo ra, uvi sientu kuia ra mantya KUNTYEE NI Ta nìya’a ña taàn vityi ra tsa ntaàn... ÑA SA’A NI Ta…`

---
### mie — Tūhun sāsávī

**Source text (first 100 chars):**
> Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…

**Tachiwin (ours)** — 33 tokens, round-trip ✅
- ids: `[327, 14561, 892, 892, 571, 1265, 49793, 18200, 2449, 19640, 5389, 632, 1221, 7843, 14961, 1408, 892, 1131, 7843, 1319, 746, 62267, 700, 938, 1598, 750, 3263, 5708, 1819, 4572, 578, 2543, 38085]`
- tokens: `['N', 'akun', 'iĠj', 'iĠj', 'it', 'oĠj', 'aĠjas', 'iĠnu', 'uĠnd', 'aĠnty', 'ilu', 'li', ',Ġs', 'uty', 'iĠkw', 'aty', 'iĠj', 'iĠs', 'uty', 'iĠnd', 'aâĢĻ', 'viĠj', 'iĠn', 'ty', 'iv', 'iĠt', 'uunĠ', 'jaĠn', 'iâĢĻ', 'iĠti', 'Ã±', 'uĠv', 'aâĢ¦']`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…`

**GPT-2** — 53 tokens, round-trip ✅
- ids: `[45, 461, 35657, 474, 72, 474, 10094, 45091, 474, 17053, 299, 12303, 299, 6814, 299, 774, 346, 32176, 11, 264, 3935, 72, 479, 47261, 48111, 474, 72, 264, 3935, 72, 299, 6814, 447, 247, 8903, 474, 72, 299, 774, 452] ...`
- tokens: `['N', 'ak', 'uni', 'Ġj', 'i', 'Ġj', 'ito', 'Ġja', 'Ġj', 'asi', 'Ġn', 'uu', 'Ġn', 'da', 'Ġn', 'ty', 'il', 'uli', ',', 'Ġs', 'uty', 'i', 'Ġk', 'wat', 'yi', 'Ġj', 'i', 'Ġs', 'uty', 'i', 'Ġn', 'da', 'âĢ', 'Ļ', 'vi', 'Ġj', 'i', 'Ġn', 'ty', 'iv'] ...`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 47 tokens, round-trip ✅
- ids: `[45, 587, 16080, 74985, 503, 6491, 12203, 503, 10426, 11148, 84, 15953, 64, 308, 1919, 321, 24520, 11, 274, 20850, 72, 30625, 266, 39172, 74985, 274, 20850, 72, 15953, 64, 529, 10176, 74985, 308, 1919, 33920, 9964, 359, 12203, 13080] ...`
- tokens: `['N', 'ak', 'uni', ' ji', ' j', 'ito', ' ja', ' j', 'asi', ' nu', 'u', ' nd', 'a', ' n', 'ty', 'il', 'uli', ',', ' s', 'uty', 'i', ' kw', 'at', 'yi', ' ji', ' s', 'uty', 'i', ' nd', 'a', '’', 'vi', ' ji', ' n', 'ty', 'ivi', ' tu', 'un', ' ja', ' ni'] ...`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…`

**GPT-4o / GPT-5.x (o200k_base)** — 41 tokens, round-trip ✅
- ids: `[152738, 6500, 24235, 441, 2955, 3165, 441, 4402, 4120, 84, 162615, 297, 1206, 311, 6824, 11, 38264, 10246, 4364, 266, 10246, 24235, 38264, 10246, 162615, 438, 4627, 24235, 297, 1206, 14709, 3334, 373, 3165, 2565, 29942, 2919, 1871, 84, 3423] ...`
- tokens: `['Nak', 'uni', ' ji', ' j', 'ito', ' ja', ' j', 'asi', ' nu', 'u', ' nda', ' n', 'ty', 'il', 'uli', ',', ' sut', 'yi', ' kw', 'at', 'yi', ' ji', ' sut', 'yi', ' nda', '’', 'vi', ' ji', ' n', 'ty', 'ivi', ' tu', 'un', ' ja', ' ni', '’i', ' ti', 'ñ', 'u', ' va'] ...`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…`

**Gemma 4** — 46 tokens, round-trip ✅
- ids: `[109865, 9183, 21327, 673, 3025, 4828, 673, 4166, 6713, 236756, 19783, 236746, 538, 1363, 543, 9548, 236764, 503, 14305, 236747, 13576, 18499, 236747, 21327, 503, 14305, 236747, 19783, 236746, 236858, 4176, 21327, 538, 1363, 14930, 4379, 602, 4828, 4962, 236858] ...`
- tokens: `['Nak', 'uni', '▁ji', '▁j', 'ito', '▁ja', '▁j', 'asi', '▁nu', 'u', '▁nd', 'a', '▁n', 'ty', 'il', 'uli', ',', '▁s', 'uty', 'i', '▁kw', 'aty', 'i', '▁ji', '▁s', 'uty', 'i', '▁nd', 'a', '’', 'vi', '▁ji', '▁n', 'ty', 'ivi', '▁tu', 'un', '▁ja', '▁ni', '’'] ...`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[58, 447, 7577, 24438, 493, 2466, 4088, 493, 2877, 3884, 97, 307, 2382, 307, 1178, 320, 10352, 24, 44474, 16541, 9852, 265, 16541, 24438, 44474, 16541, 307, 2382, 524, 5028, 24438, 307, 1178, 11627, 4370, 309, 4088, 5737, 70687, 8209] ...`
- tokens: `['N', 'ak', 'uni', 'Ġji', 'Ġj', 'ito', 'Ġja', 'Ġj', 'asi', 'Ġnu', 'u', 'Ġn', 'da', 'Ġn', 'ty', 'il', 'uli', ',', 'Ġsut', 'yi', 'Ġkw', 'at', 'yi', 'Ġji', 'Ġsut', 'yi', 'Ġn', 'da', 'âĢĻ', 'vi', 'Ġji', 'Ġn', 'ty', 'ivi', 'Ġtu', 'un', 'Ġja', 'Ġni', 'âĢĻi', 'Ġti'] ...`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…`

**Mistral Large 3** — 33 tokens, round-trip ❌
- ids: `[1078, 1489, 1384, 2043, 2043, 3424, 1106, 59410, 12505, 2042, 93378, 1318, 13636, 34361, 41078, 1552, 1119, 39433, 2043, 1275, 41078, 1629, 1430, 2043, 1594, 1121, 1354, 3111, 30222, 6724, 6770, 1241, 89144]`
- tokens: `['N', 'ak', 'un', 'ij', 'ij', 'ito', 'j', 'ajas', 'inu', 'und', 'anty', 'il', 'uli', ',s', 'uty', 'ik', 'w', 'aty', 'ij', 'is', 'uty', 'ind', 'av', 'ij', 'int', 'y', 'iv', 'itu', 'unj', 'ani', 'iti', 'ñ', 'uva']`
- decoded: `Nakunijijitojajasinuundantyiluli,sutyikwatyijisutyindavijintyivituunjaniitiñuva`

**Qwen3.8** — 47 tokens, round-trip ✅
- ids: `[45, 570, 15244, 71374, 492, 6156, 11598, 492, 9911, 10589, 84, 15124, 64, 307, 1816, 319, 22864, 11, 274, 19621, 72, 28562, 266, 36814, 71374, 274, 19621, 72, 15124, 64, 515, 9676, 71374, 307, 1816, 31732, 9473, 354, 11598, 12421] ...`
- tokens: `['N', 'ak', 'uni', 'Ġji', 'Ġj', 'ito', 'Ġja', 'Ġj', 'asi', 'Ġnu', 'u', 'Ġnd', 'a', 'Ġn', 'ty', 'il', 'uli', ',', 'Ġs', 'uty', 'i', 'Ġkw', 'at', 'yi', 'Ġji', 'Ġs', 'uty', 'i', 'Ġnd', 'a', 'âĢĻ', 'vi', 'Ġji', 'Ġn', 'ty', 'ivi', 'Ġtu', 'un', 'Ġja', 'Ġni'] ...`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…`

**DeepSeek-V4-Flash** — 47 tokens, round-trip ✅
- ids: `[48, 480, 20809, 33849, 597, 7221, 9739, 597, 7132, 12949, 87, 39350, 67, 313, 1189, 321, 14045, 14, 269, 19903, 75, 25101, 28027, 75, 33849, 269, 19903, 75, 39350, 67, 442, 7372, 33849, 313, 1189, 18463, 9100, 371, 9739, 6157] ...`
- tokens: `['N', 'ak', 'uni', 'Ġji', 'Ġj', 'ito', 'Ġja', 'Ġj', 'asi', 'Ġnu', 'u', 'Ġnd', 'a', 'Ġn', 'ty', 'il', 'uli', ',', 'Ġs', 'uty', 'i', 'Ġkw', 'aty', 'i', 'Ġji', 'Ġs', 'uty', 'i', 'Ġnd', 'a', 'âĢĻ', 'vi', 'Ġji', 'Ġn', 'ty', 'ivi', 'Ġtu', 'un', 'Ġja', 'Ġni'] ...`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…`

**GLM-5.2** — 47 tokens, round-trip ✅
- ids: `[45, 585, 15693, 73311, 502, 6357, 11931, 502, 10210, 10903, 84, 15569, 64, 308, 1881, 321, 23537, 11, 274, 20196, 72, 29413, 266, 37873, 73311, 274, 20196, 72, 15569, 64, 527, 9966, 73311, 308, 1881, 32666, 9760, 359, 11931, 12782] ...`
- tokens: `['N', 'ak', 'uni', 'Ġji', 'Ġj', 'ito', 'Ġja', 'Ġj', 'asi', 'Ġnu', 'u', 'Ġnd', 'a', 'Ġn', 'ty', 'il', 'uli', ',', 'Ġs', 'uty', 'i', 'Ġkw', 'at', 'yi', 'Ġji', 'Ġs', 'uty', 'i', 'Ġnd', 'a', 'âĢĻ', 'vi', 'Ġji', 'Ġn', 'ty', 'ivi', 'Ġtu', 'un', 'Ġja', 'Ġni'] ...`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…`

**Kimi K2.6** — 47 tokens, round-trip ✅
- ids: `[45, 732, 19555, 61382, 712, 12432, 17001, 712, 16554, 25181, 84, 19997, 64, 326, 1276, 334, 26480, 11, 278, 32595, 72, 26290, 266, 43483, 61382, 278, 32595, 72, 19997, 64, 553, 14691, 61382, 326, 1276, 47009, 19977, 445, 17001, 13126] ...`
- tokens: `['N', 'ak', 'uni', 'Ġji', 'Ġj', 'ito', 'Ġja', 'Ġj', 'asi', 'Ġnu', 'u', 'Ġnd', 'a', 'Ġn', 'ty', 'il', 'uli', ',', 'Ġs', 'uty', 'i', 'Ġkw', 'at', 'yi', 'Ġji', 'Ġs', 'uty', 'i', 'Ġnd', 'a', 'âĢĻ', 'vi', 'Ġji', 'Ġn', 'ty', 'ivi', 'Ġtu', 'un', 'Ġja', 'Ġni'] ...`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…`

**NLLB-200** — 37 tokens, round-trip ❌
- ids: `[10128, 1344, 850, 61, 903, 423, 61, 415, 51307, 2850, 1006, 32581, 2317, 248079, 11864, 486, 73828, 486, 850, 11864, 486, 2850, 3, 356, 850, 1006, 486, 356, 66256, 423, 158, 3, 248062, 206, 15119, 287, 284]`
- tokens: `['▁Nak', 'uni', '▁ji', '▁j', 'ito', '▁ja', '▁j', 'asi', '▁nuu', '▁nda', '▁nt', 'yil', 'uli', ',', '▁sut', 'yi', '▁kwat', 'yi', '▁ji', '▁sut', 'yi', '▁nda', '<unk>', 'vi', '▁ji', '▁nt', 'yi', 'vi', '▁tuun', '▁ja', '▁ni', '<unk>', 'i', '▁ti', 'ñu', '▁va', '...']`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda<unk>vi ji ntyivi tuun ja ni<unk>i…`

**ByT5 (pure byte-level)** — 108 tokens, round-trip ✅
- ids: `[81, 100, 110, 120, 113, 108, 35, 109, 108, 35, 109, 108, 119, 114, 35, 109, 100, 35, 109, 100, 118, 108, 35, 113, 120, 120, 35, 113, 103, 100, 35, 113, 119, 124, 108, 111, 120, 111, 108, 47] ...`
- tokens: `['N', 'a', 'k', 'u', 'n', 'i', ' ', 'j', 'i', ' ', 'j', 'i', 't', 'o', ' ', 'j', 'a', ' ', 'j', 'a', 's', 'i', ' ', 'n', 'u', 'u', ' ', 'n', 'd', 'a', ' ', 'n', 't', 'y', 'i', 'l', 'u', 'l', 'i', ','] ...`
- decoded: `Nakuni ji jito ja jasi nuu nda ntyiluli, sutyi kwatyi ji sutyi nda’vi ji ntyivi tuun ja ni’i tiñu va…`

---
### mio — Tuhun Ñuun Ñucaan

**Source text (first 100 chars):**
> kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…

**Tachiwin (ours)** — 30 tokens, round-trip ✅
- ids: `[36630, 1736, 1523, 40635, 578, 2618, 14811, 1122, 644, 6687, 27100, 1111, 6766, 760, 6052, 2205, 10656, 44985, 3017, 707, 3987, 40635, 578, 1233, 27575, 594, 4986, 11422, 2238, 1506]`
- tokens: `['kuku', 'uĠÃ±', 'aĠku', 'eĠtuêŀĮunĠ', 'Ã±', 'aĠnt', 'Ã¡ku', 'Ã¡êŀĮ', 'aĠt', 'uêŀĮun', '.ĠTaĠn', 'Ã¹', 'ÃºĠs', 'Ãł', 'êŀĮanĠ', 'yoêŀĮ', 'oĠty', 'aĠyeeĠ', 'kan', 'ku', 'uĠku', 'eĠtuêŀĮunĠ', 'Ã±', 'aĠts', 'Ã¡ty', 'Ãº', 'unĠn', 'ÃłĠt', 'aku', 'âĢ¦']`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

**GPT-2** — 74 tokens, round-trip ✅
- ids: `[74, 2724, 12303, 6184, 109, 64, 479, 518, 12777, 166, 252, 234, 403, 6184, 109, 64, 299, 83, 6557, 23063, 6557, 166, 252, 234, 64, 12777, 166, 252, 234, 403, 13, 11940, 299, 127, 117, 21356, 264, 24247, 166, 252] ...`
- tokens: `['k', 'uk', 'uu', 'ĠÃ', '±', 'a', 'Ġk', 'ue', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', 'ĠÃ', '±', 'a', 'Ġn', 't', 'Ã¡', 'ku', 'Ã¡', 'ê', 'ŀ', 'Į', 'a', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', '.', 'ĠTa', 'Ġn', 'Ã', '¹', 'Ãº', 'Ġs', 'Ãł', 'ê', 'ŀ'] ...`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 72 tokens, round-trip ✅
- ids: `[74, 3178, 31172, 1717, 109, 64, 597, 361, 9964, 166, 252, 234, 359, 1717, 109, 64, 32512, 1995, 12407, 1995, 166, 252, 234, 64, 9964, 166, 252, 234, 359, 13, 24172, 308, 15273, 6792, 274, 6496, 166, 252, 234, 276] ...`
- tokens: `['k', 'uk', 'uu', ' �', '�', 'a', ' k', 'ue', ' tu', '�', '�', '�', 'un', ' �', '�', 'a', ' nt', 'á', 'ku', 'á', '�', '�', '�', 'a', ' tu', '�', '�', '�', 'un', '.', ' Ta', ' n', 'ù', 'ú', ' s', 'à', '�', '�', '�', 'an'] ...`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

**GPT-4o / GPT-5.x (o200k_base)** — 66 tokens, round-trip ✅
- ids: `[189680, 9084, 47973, 64, 372, 466, 3334, 166, 252, 234, 373, 47973, 64, 7646, 449, 4159, 449, 166, 252, 234, 64, 3334, 166, 252, 234, 373, 13, 13671, 297, 3702, 1042, 265, 708, 166, 252, 234, 270, 7243, 166, 252] ...`
- tokens: `['kuk', 'uu', ' ñ', 'a', ' k', 'ue', ' tu', '�', '�', '�', 'un', ' ñ', 'a', ' nt', 'á', 'ku', 'á', '�', '�', '�', 'a', ' tu', '�', '�', '�', 'un', '.', ' Ta', ' n', 'ù', 'ú', ' s', 'à', '�', '�', '�', 'an', ' yo', '�', '�'] ...`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

**Gemma 4** — 54 tokens, round-trip ✅
- ids: `[236767, 21860, 236756, 236743, 10560, 136086, 4379, 243265, 602, 236743, 10560, 50966, 236898, 4581, 236898, 243265, 236746, 4379, 243265, 602, 236761, 13872, 538, 237414, 237066, 503, 236937, 243265, 508, 12385, 243265, 236748, 494, 2373, 570, 2167, 620, 1181, 31249, 136086] ...`
- tokens: `['k', 'uku', 'u', '▁', 'ña', '▁kue', '▁tu', 'ꞌ', 'un', '▁', 'ña', '▁nt', 'á', 'ku', 'á', 'ꞌ', 'a', '▁tu', 'ꞌ', 'un', '.', '▁Ta', '▁n', 'ù', 'ú', '▁s', 'à', 'ꞌ', 'an', '▁yo', 'ꞌ', 'o', '▁t', 'ya', '▁y', 'ee', '▁k', 'ank', 'uu', '▁kue'] ...`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

**Meta Muse Glimmer** — 68 tokens, round-trip ✅
- ids: `[87, 22392, 97, 131440, 77, 383, 458, 4370, 177, 252, 234, 309, 131440, 77, 31501, 463, 3564, 463, 177, 252, 234, 77, 4370, 177, 252, 234, 309, 26, 16383, 307, 2908, 1270, 268, 696, 177, 252, 234, 270, 18686, 177] ...`
- tokens: `['k', 'uku', 'u', 'ĠÃ±', 'a', 'Ġk', 'ue', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', 'ĠÃ±', 'a', 'Ġnt', 'Ã¡', 'ku', 'Ã¡', 'ê', 'ŀ', 'Į', 'a', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', '.', 'ĠTa', 'Ġn', 'Ã¹', 'Ãº', 'Ġs', 'Ãł', 'ê', 'ŀ', 'Į', 'an', 'Ġyo', 'ê'] ...`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

**Mistral Large 3** — 39 tokens, round-trip ❌
- ids: `[1107, 28458, 1117, 1241, 19179, 39098, 1384, 1241, 1450, 1225, 4106, 1225, 8430, 1384, 6847, 1271, 1249, 1250, 1115, 1224, 2653, 4880, 1121, 36873, 2166, 2395, 1117, 28458, 39098, 1384, 1241, 2476, 1225, 2760, 1250, 7624, 1224, 1116, 19179]`
- tokens: `['k', 'uku', 'u', 'ñ', 'aku', 'etu', 'un', 'ñ', 'ant', 'á', 'ku', 'á', 'atu', 'un', '.T', 'an', 'ù', 'ú', 's', 'à', 'any', 'oot', 'y', 'aye', 'ek', 'ank', 'u', 'uku', 'etu', 'un', 'ñ', 'ats', 'á', 'ty', 'ú', 'unn', 'à', 't', 'aku']`
- decoded: `kukuuñakuetuunñantákuáatuun.Tanùúsàanyootyayeekankuukuetuunñatsátyúunnàtaku`

**Qwen3.8** — 69 tokens, round-trip ✅
- ids: `[74, 3001, 29088, 1624, 109, 64, 210113, 9473, 166, 252, 234, 354, 1624, 109, 64, 30379, 1886, 11788, 1886, 166, 252, 234, 64, 9473, 166, 252, 234, 354, 13, 22567, 307, 14495, 6445, 274, 6161, 166, 252, 234, 276, 28534] ...`
- tokens: `['k', 'uk', 'uu', 'ĠÃ', '±', 'a', 'Ġkue', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', 'ĠÃ', '±', 'a', 'Ġnt', 'Ã¡', 'ku', 'Ã¡', 'ê', 'ŀ', 'Į', 'a', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', '.', 'ĠTa', 'Ġn', 'Ã¹', 'Ãº', 'Ġs', 'Ãł', 'ê', 'ŀ', 'Į', 'an', 'Ġyo'] ...`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

**DeepSeek-V4-Flash** — 69 tokens, round-trip ✅
- ids: `[77, 29739, 87, 110007, 67, 473, 614, 9100, 169, 255, 237, 371, 110007, 67, 86578, 973, 6648, 973, 169, 255, 237, 67, 9100, 169, 255, 237, 371, 16, 19282, 313, 8841, 4180, 269, 3221, 169, 255, 237, 276, 48748, 169] ...`
- tokens: `['k', 'uku', 'u', 'ĠÃ±', 'a', 'Ġk', 'ue', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', 'ĠÃ±', 'a', 'Ġnt', 'Ã¡', 'ku', 'Ã¡', 'ê', 'ŀ', 'Į', 'a', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', '.', 'ĠTa', 'Ġn', 'Ã¹', 'Ãº', 'Ġs', 'Ãł', 'ê', 'ŀ', 'Į', 'an', 'Ġyo', 'ê'] ...`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

**GLM-5.2** — 72 tokens, round-trip ✅
- ids: `[74, 3101, 29955, 1683, 109, 64, 595, 361, 9760, 166, 252, 234, 359, 1683, 109, 64, 31281, 1953, 12127, 1953, 166, 252, 234, 64, 9760, 166, 252, 234, 359, 13, 23228, 308, 14914, 6654, 274, 6362, 166, 252, 234, 276] ...`
- tokens: `['k', 'uk', 'uu', 'ĠÃ', '±', 'a', 'Ġk', 'ue', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', 'ĠÃ', '±', 'a', 'Ġnt', 'Ã¡', 'ku', 'Ã¡', 'ê', 'ŀ', 'Į', 'a', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', '.', 'ĠTa', 'Ġn', 'Ã¹', 'Ãº', 'Ġs', 'Ãł', 'ê', 'ŀ', 'Į', 'an'] ...`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

**Kimi K2.6** — 72 tokens, round-trip ✅
- ids: `[74, 4756, 46440, 3648, 109, 64, 718, 434, 19977, 166, 252, 234, 445, 3648, 109, 64, 47598, 3187, 15759, 3187, 166, 252, 234, 64, 19977, 166, 252, 234, 445, 13, 33223, 326, 27055, 9654, 278, 10615, 166, 252, 234, 279] ...`
- tokens: `['k', 'uk', 'uu', 'ĠÃ', '±', 'a', 'Ġk', 'ue', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', 'ĠÃ', '±', 'a', 'Ġnt', 'Ã¡', 'ku', 'Ã¡', 'ê', 'ŀ', 'Į', 'a', 'Ġtu', 'ê', 'ŀ', 'Į', 'un', '.', 'ĠTa', 'Ġn', 'Ã¹', 'Ãº', 'Ġs', 'Ãł', 'ê', 'ŀ', 'Į', 'an'] ...`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

**NLLB-200** — 44 tokens, round-trip ❌
- ids: `[9564, 248068, 18195, 10791, 334, 252109, 24, 18195, 1006, 248140, 203, 248140, 252109, 248060, 334, 252109, 24, 248075, 1700, 38255, 248255, 38671, 252109, 4, 533, 252109, 248064, 7, 115, 42064, 399, 31767, 10791, 334, 252109, 24, 18195, 863, 146351, 248255] ...`
- tokens: `['▁kuku', 'u', '▁ña', '▁kue', '▁tu', 'ꞌ', 'un', '▁ña', '▁nt', 'á', 'ku', 'á', 'ꞌ', 'a', '▁tu', 'ꞌ', 'un', '.', '▁Ta', '▁nù', 'ú', '▁sà', 'ꞌ', 'an', '▁yo', 'ꞌ', 'o', '▁t', 'ya', '▁yee', '▁kan', 'kuu', '▁kue', '▁tu', 'ꞌ', 'un', '▁ña', '▁ts', 'áty', 'ú'] ...`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

**ByT5 (pure byte-level)** — 126 tokens, round-trip ✅
- ids: `[110, 120, 110, 120, 120, 35, 198, 180, 100, 35, 110, 120, 104, 35, 119, 120, 237, 161, 143, 120, 113, 35, 198, 180, 100, 35, 113, 119, 198, 164, 110, 120, 198, 164, 237, 161, 143, 100, 35, 119] ...`
- tokens: `['k', 'u', 'k', 'u', 'u', ' ', 'Ã', '±', 'a', ' ', 'k', 'u', 'e', ' ', 't', 'u', 'ê', '\x9e', '\x8c', 'u', 'n', ' ', 'Ã', '±', 'a', ' ', 'n', 't', 'Ã', '¡', 'k', 'u', 'Ã', '¡', 'ê', '\x9e', '\x8c', 'a', ' ', 't'] ...`
- decoded: `kukuu ña kue tuꞌun ña ntákuáꞌa tuꞌun. Ta nùú sàꞌan yoꞌo tya yee kankuu kue tuꞌun ña tsátyúun nà taku…`

---
### nhx — Melaꞌtájto̱l

**Source text (first 100 chars):**
> Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…

**Tachiwin (ours)** — 29 tokens, round-trip ✅
- ids: `[314, 642, 56417, 4577, 57772, 9991, 1236, 661, 2613, 5818, 350, 1799, 2152, 40822, 357, 10767, 540, 22786, 7966, 57524, 22718, 1254, 332, 41191, 2534, 61265, 925, 17563, 1506]`
- tokens: `['A', 'mo', 'xtla', 'max', 'tilistliĠ', 'pamp', 'aĠma', 'se', 'wal', 'altep', 'e', 'may', 'omeĠ', 'iwanĠt', 'l', 'ilik', 'eĠ', 'ipamp', 'atik', 'aĠkok', 'olist', 'liĠ', 'S', 'ARS-', 'Co', 'V-2', 'Ġ(', 'COVID-19', 'âĢ¦']`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

**GPT-2** — 47 tokens, round-trip ✅
- ids: `[5840, 78, 742, 75, 1689, 742, 346, 396, 4528, 279, 13299, 12422, 413, 282, 2501, 538, 368, 323, 462, 1312, 8149, 256, 75, 346, 522, 20966, 696, 265, 9232, 479, 482, 349, 396, 4528, 311, 27415, 12, 7222, 53, 12] ...`
- tokens: `['Am', 'o', 'xt', 'l', 'ama', 'xt', 'il', 'ist', 'li', 'Ġp', 'ampa', 'Ġmas', 'ew', 'al', 'alt', 'ep', 'em', 'ay', 'ome', 'Ġi', 'wan', 'Ġt', 'l', 'il', 'ike', 'Ġip', 'amp', 'at', 'ika', 'Ġk', 'ok', 'ol', 'ist', 'li', 'ĠS', 'ARS', '-', 'Co', 'V', '-'] ...`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 41 tokens, round-trip ✅
- ids: `[6219, 78, 2302, 24705, 710, 1678, 380, 747, 281, 23465, 9427, 365, 278, 278, 91998, 336, 352, 638, 602, 16965, 30896, 321, 3043, 6125, 1141, 266, 11755, 90637, 35775, 747, 328, 17485, 87271, 53, 12, 17, 320, 79063, 12, 777] ...`
- tokens: `['Am', 'o', 'xt', 'lam', 'ax', 'til', 'ist', 'li', ' p', 'ampa', ' mas', 'ew', 'al', 'al', 'tep', 'em', 'ay', 'ome', ' i', 'wan', ' tl', 'il', 'ike', ' ip', 'amp', 'at', 'ika', ' kok', 'olist', 'li', ' S', 'ARS', '-Co', 'V', '-', '2', ' (', 'COVID', '-', '19'] ...`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

**GPT-4o / GPT-5.x (o200k_base)** — 37 tokens, round-trip ✅
- ids: `[32, 3690, 711, 42804, 711, 135310, 1307, 275, 23849, 112979, 22314, 280, 46794, 347, 356, 747, 575, 10091, 14348, 311, 970, 7993, 1515, 197315, 20016, 84201, 1307, 87754, 73081, 53, 12, 17, 350, 60115, 12, 858, 1131]`
- tokens: `['A', 'mo', 'xt', 'lama', 'xt', 'ilist', 'li', ' p', 'ampa', ' mase', 'wal', 'al', 'tep', 'em', 'ay', 'ome', ' i', 'wan', ' tl', 'il', 'ike', ' ip', 'amp', 'atika', ' kok', 'olist', 'li', ' SARS', '-Co', 'V', '-', '2', ' (', 'COVID', '-', '19', '…']`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[236776, 1289, 903, 49751, 903, 543, 617, 1554, 510, 22368, 4397, 641, 514, 66544, 86168, 571, 761, 858, 9436, 68458, 543, 985, 11991, 1414, 502, 4465, 36191, 95405, 1554, 54327, 236772, 54059, 236772, 236778, 568, 38543, 236772, 236770, 236819, 237064]`
- tokens: `['A', 'mo', 'xt', 'lama', 'xt', 'il', 'ist', 'li', '▁p', 'ampa', '▁mas', 'ew', 'al', 'alte', 'pem', 'ay', 'ome', '▁i', 'wan', '▁tl', 'il', 'ike', '▁ip', 'amp', 'at', 'ika', '▁kok', 'olist', 'li', '▁SARS', '-', 'CoV', '-', '2', '▁(', 'COVID', '-', '1', '9', '…']`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

**Meta Muse Glimmer** — 39 tokens, round-trip ✅
- ids: `[45, 3615, 483, 44872, 483, 149363, 977, 276, 21553, 287, 635, 18404, 278, 41933, 347, 409, 912, 597, 12892, 44506, 320, 1411, 14214, 1594, 265, 4055, 33106, 67773, 977, 65140, 48238, 66, 25, 30, 330, 66308, 25, 656, 1456]`
- tokens: `['A', 'mo', 'xt', 'lama', 'xt', 'ilist', 'li', 'Ġp', 'ampa', 'Ġm', 'ase', 'wal', 'al', 'tep', 'em', 'ay', 'ome', 'Ġi', 'wan', 'Ġtl', 'il', 'ike', 'Ġip', 'amp', 'at', 'ika', 'Ġkok', 'olist', 'li', 'ĠSARS', '-Co', 'V', '-', '2', 'Ġ(', 'COVID', '-', '19', 'âĢ¦']`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

**Mistral Large 3** — 40 tokens, round-trip ❌
- ids: `[1065, 5464, 1637, 82866, 1637, 1318, 1416, 45541, 2372, 1325, 1661, 21836, 60072, 1112, 1356, 1417, 1798, 114919, 1450, 1108, 1318, 2150, 1586, 2372, 13829, 1489, 1662, 122518, 1978, 1083, 22216, 24425, 1086, 1045, 1050, 1040, 68688, 1045, 1049, 1057]`
- tokens: `['A', 'mo', 'xt', 'lama', 'xt', 'il', 'ist', 'lip', 'amp', 'am', 'ase', 'wal', 'alte', 'p', 'em', 'ay', 'ome', 'iw', 'ant', 'l', 'il', 'ike', 'ip', 'amp', 'atik', 'ak', 'ok', 'olist', 'li', 'S', 'ARS', '-Co', 'V', '-', '2', '(', 'COVID', '-', '1', '9']`
- decoded: `AmoxtlamaxtilistlipampamasewalaltepemayomeiwantlilikeipampatikakokolistliSARS-CoV-2(COVID-19`

**Qwen3.8** — 40 tokens, round-trip ✅
- ids: `[5901, 78, 2180, 23027, 686, 1589, 375, 719, 280, 21936, 8970, 360, 278, 278, 87767, 334, 347, 617, 585, 16068, 28822, 319, 2875, 5808, 1085, 215363, 86457, 33527, 719, 194806, 83197, 53, 12, 17, 318, 75292, 12, 16, 24, 1873]`
- tokens: `['Am', 'o', 'xt', 'lam', 'ax', 'til', 'ist', 'li', 'Ġp', 'ampa', 'Ġmas', 'ew', 'al', 'al', 'tep', 'em', 'ay', 'ome', 'Ġi', 'wan', 'Ġtl', 'il', 'ike', 'Ġip', 'amp', 'atika', 'Ġkok', 'olist', 'li', 'ĠSARS', '-Co', 'V', '-', '2', 'Ġ(', 'COVID', '-', '1', '9', 'âĢ¦']`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

**DeepSeek-V4-Flash** — 41 tokens, round-trip ✅
- ids: `[35, 7129, 829, 78, 4699, 829, 321, 435, 2198, 280, 36372, 292, 726, 22711, 282, 58903, 381, 386, 661, 1008, 13316, 99481, 321, 1040, 25341, 2030, 268, 6183, 473, 70586, 435, 2198, 36720, 38542, 15, 20, 343, 49297, 15, 511] ...`
- tokens: `['A', 'mo', 'xt', 'l', 'ama', 'xt', 'il', 'ist', 'li', 'Ġp', 'ampa', 'Ġm', 'ase', 'wal', 'al', 'tep', 'em', 'ay', 'ome', 'Ġi', 'wan', 'Ġtl', 'il', 'ike', 'Ġip', 'amp', 'at', 'ika', 'Ġk', 'okol', 'ist', 'li', 'ĠSARS', '-CoV', '-', '2', 'Ġ(', 'COVID', '-', '19'] ...`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

**GLM-5.2** — 41 tokens, round-trip ✅
- ids: `[6091, 78, 2252, 23705, 706, 1646, 380, 742, 281, 22580, 9240, 365, 278, 278, 90142, 336, 352, 635, 600, 16540, 29681, 321, 2970, 5997, 1121, 266, 11491, 88796, 34504, 742, 328, 17029, 85459, 53, 12, 17, 320, 77337, 12, 98729] ...`
- tokens: `['Am', 'o', 'xt', 'lam', 'ax', 'til', 'ist', 'li', 'Ġp', 'ampa', 'Ġmas', 'ew', 'al', 'al', 'tep', 'em', 'ay', 'ome', 'Ġi', 'wan', 'Ġtl', 'il', 'ike', 'Ġip', 'amp', 'at', 'ika', 'Ġkok', 'olist', 'li', 'ĠS', 'ARS', '-Co', 'V', '-', '2', 'Ġ(', 'COVID', '-', '19'] ...`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

**Kimi K2.6** — 42 tokens, round-trip ✅
- ids: `[8542, 1691, 13941, 128749, 3777, 461, 2504, 286, 43079, 18313, 479, 283, 283, 1027, 425, 26472, 873, 1032, 20204, 54080, 334, 4621, 10281, 2139, 266, 11897, 124105, 79008, 2504, 368, 33862, 12, 9604, 53, 12, 17, 347, 11717, 16040, 12] ...`
- tokens: `['Am', 'ox', 'tl', 'amax', 'til', 'ist', 'li', 'Ġp', 'ampa', 'Ġmas', 'ew', 'al', 'al', 'te', 'pe', 'may', 'ome', 'Ġi', 'wan', 'Ġtl', 'il', 'ike', 'Ġip', 'amp', 'at', 'ika', 'Ġkok', 'olist', 'li', 'ĠS', 'ARS', '-', 'Co', 'V', '-', '2', 'Ġ(', 'CO', 'VID', '-'] ...`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

**NLLB-200** — 35 tokens, round-trip ❌
- ids: `[73488, 3993, 3919, 248153, 2982, 290, 25, 2384, 273, 40848, 3791, 248069, 58726, 64, 88, 1219, 229468, 92810, 5866, 5853, 897, 167685, 3530, 93, 290, 25, 100999, 248105, 86932, 3067, 104, 18116, 30412, 7737, 284]`
- tokens: `['▁Amo', 'xt', 'lama', 'x', 'til', 'ist', 'li', '▁pam', 'pa', '▁mase', 'wala', 'l', 'tep', 'em', 'ay', 'ome', '▁iwan', '▁tli', 'like', '▁ip', 'amp', 'atika', '▁kok', 'ol', 'ist', 'li', '▁SARS', '-', 'CoV', '-2', '▁(', 'CO', 'VID', '-19', '...']`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[68, 112, 114, 123, 119, 111, 100, 112, 100, 123, 119, 108, 111, 108, 118, 119, 111, 108, 35, 115, 100, 112, 115, 100, 35, 112, 100, 118, 104, 122, 100, 111, 100, 111, 119, 104, 115, 104, 112, 100] ...`
- tokens: `['A', 'm', 'o', 'x', 't', 'l', 'a', 'm', 'a', 'x', 't', 'i', 'l', 'i', 's', 't', 'l', 'i', ' ', 'p', 'a', 'm', 'p', 'a', ' ', 'm', 'a', 's', 'e', 'w', 'a', 'l', 'a', 'l', 't', 'e', 'p', 'e', 'm', 'a'] ...`
- decoded: `Amoxtlamaxtilistli pampa masewalaltepemayome iwan tlilike ipampatika kokolistli SARS-CoV-2 (COVID-19…`

---
### nhe — Mexkatl

**Source text (first 100 chars):**
> DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …

**Tachiwin (ours)** — 29 tokens, round-trip ✅
- ids: `[2210, 6524, 1765, 14774, 28335, 4232, 20079, 1554, 1046, 10770, 1504, 1409, 38417, 1504, 4187, 2917, 46404, 933, 55898, 34880, 7677, 58877, 17690, 31321, 2612, 33238, 49391, 61554, 1506]`
- tokens: `['DE', 'CL', 'AR', 'ACIÃĵN', 'ĠUN', 'IV', 'ERS', 'AL', 'ĠS', 'OB', 'RE', 'ĠL', 'OSĠDE', 'RE', 'CH', 'OS', 'ĠDEĠLOS', 'ĠP', 'UEB', 'LOS', 'ĠIN', 'DÃį', 'GEN', 'ASĠ', 'On', 'axtalab', 'ĠkâĢĻalĠanĠ', 'NacionesĠUnidasĠ', 'âĢ¦']`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …`

**GPT-2** — 46 tokens, round-trip ✅
- ids: `[41374, 43, 1503, 2246, 40, 127, 241, 45, 49677, 1847, 311, 9864, 2200, 406, 2640, 360, 1137, 25994, 2640, 5550, 406, 2640, 350, 8924, 9148, 2640, 24413, 38638, 35353, 1921, 1550, 64, 742, 282, 397, 479, 447, 247, 282, 281] ...`
- tokens: `['DEC', 'L', 'AR', 'AC', 'I', 'Ã', 'ĵ', 'N', 'ĠUNIVERS', 'AL', 'ĠS', 'OB', 'RE', 'ĠL', 'OS', 'ĠD', 'ER', 'ECH', 'OS', 'ĠDE', 'ĠL', 'OS', 'ĠP', 'UE', 'BL', 'OS', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠOn', 'a', 'xt', 'al', 'ab', 'Ġk', 'âĢ', 'Ļ', 'al', 'Ġan'] ...`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 36 tokens, round-trip ✅
- ids: `[22570, 946, 89775, 65899, 984, 5745, 33, 793, 53787, 423, 43272, 2198, 3204, 3467, 53787, 393, 2279, 33, 38658, 19877, 53320, 11332, 1950, 1952, 710, 51977, 370, 597, 529, 278, 459, 452, 12712, 1252, 17449, 4696]`
- tokens: `['DECL', 'AR', 'ACIÓN', ' UNIVERS', 'AL', ' SO', 'B', 'RE', ' LOS', ' D', 'ERE', 'CH', 'OS', ' DE', ' LOS', ' P', 'UE', 'B', 'LOS', ' IND', 'Í', 'GEN', 'AS', ' On', 'ax', 'tal', 'ab', ' k', '’', 'al', ' an', ' N', 'aciones', ' Un', 'idas', ' …']`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …`

**GPT-4o / GPT-5.x (o200k_base)** — 30 tokens, round-trip ✅
- ids: `[54217, 1312, 55801, 107221, 1483, 159744, 53993, 152527, 3583, 3360, 4386, 53993, 398, 3827, 33, 51571, 37642, 8463, 15296, 2158, 121715, 711, 280, 378, 372, 45224, 448, 157550, 110921, 3762]`
- tokens: `['DECL', 'AR', 'ACIÓN', ' UNIVERS', 'AL', ' SOBRE', ' LOS', ' DERE', 'CH', 'OS', ' DE', ' LOS', ' P', 'UE', 'B', 'LOS', ' IND', 'Í', 'GEN', 'AS', ' Ona', 'xt', 'al', 'ab', ' k', '’al', ' an', ' Naciones', ' Unidas', ' …']`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …`

**Gemma 4** — 32 tokens, round-trip ✅
- ids: `[109511, 1425, 61282, 153499, 1565, 164030, 1357, 64276, 622, 17756, 2293, 3354, 4216, 64276, 593, 4708, 8017, 3354, 18524, 238999, 16667, 2371, 168292, 903, 189797, 620, 236858, 514, 614, 160635, 142454, 7881]`
- tokens: `['DECL', 'AR', 'ACIÓN', '▁UNIVERS', 'AL', '▁SOB', 'RE', '▁LOS', '▁D', 'ERE', 'CH', 'OS', '▁DE', '▁LOS', '▁P', 'UE', 'BL', 'OS', '▁IND', 'Í', 'GEN', 'AS', '▁Ona', 'xt', 'alab', '▁k', '’', 'al', '▁an', '▁Naciones', '▁Unidas', '▁…']`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …`

**Meta Muse Glimmer** — 32 tokens, round-trip ✅
- ids: `[2002, 5823, 1281, 47500, 67470, 1294, 144740, 63352, 401, 7788, 2995, 3154, 3710, 63352, 375, 4021, 46, 55633, 47736, 16302, 16776, 2082, 195949, 483, 278, 378, 383, 39523, 315, 112997, 91848, 4410]`
- tokens: `['DE', 'CL', 'AR', 'ACIÃĵN', 'ĠUNIVERS', 'AL', 'ĠSOBRE', 'ĠLOS', 'ĠD', 'ERE', 'CH', 'OS', 'ĠDE', 'ĠLOS', 'ĠP', 'UE', 'B', 'LOS', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠOna', 'xt', 'al', 'ab', 'Ġk', 'âĢĻal', 'Ġan', 'ĠNaciones', 'ĠUnidas', 'ĠâĢ¦']`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …`

**Mistral Large 3** — 42 tokens, round-trip ❌
- ids: `[5088, 8534, 3905, 5193, 1073, 1211, 1078, 8929, 6217, 17961, 4286, 19124, 1066, 3609, 1076, 6964, 1068, 12457, 7247, 6964, 5088, 1076, 6964, 1080, 8489, 30631, 6964, 32640, 1205, 19527, 3251, 19124, 2302, 1637, 1279, 1401, 1107, 16013, 1078, 6389] ...`
- tokens: `['DE', 'CL', 'AR', 'AC', 'I', 'Ó', 'N', 'UN', 'IV', 'ERS', 'AL', 'SO', 'B', 'RE', 'L', 'OS', 'D', 'ERE', 'CH', 'OS', 'DE', 'L', 'OS', 'P', 'UE', 'BL', 'OS', 'IND', 'Í', 'GE', 'NA', 'SO', 'na', 'xt', 'al', 'ab', 'k', 'alan', 'N', 'aciones'] ...`
- decoded: `DECLARACIÓNUNIVERSALSOBRELOSDERECHOSDELOSPUEBLOSINDÍGENASOnaxtalabkalanNacionesUnidas`

**Qwen3.8** — 32 tokens, round-trip ✅
- ids: `[21145, 905, 85622, 62606, 939, 197958, 50914, 414, 40775, 2080, 3026, 3276, 50914, 387, 2158, 33, 36314, 18733, 50467, 10762, 1846, 1848, 686, 49165, 365, 580, 515, 278, 449, 217172, 196154, 4444]`
- tokens: `['DECL', 'AR', 'ACIÃĵN', 'ĠUNIVERS', 'AL', 'ĠSOBRE', 'ĠLOS', 'ĠD', 'ERE', 'CH', 'OS', 'ĠDE', 'ĠLOS', 'ĠP', 'UE', 'B', 'LOS', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠOn', 'ax', 'tal', 'ab', 'Ġk', 'âĢĻ', 'al', 'Ġan', 'ĠNaciones', 'ĠUnidas', 'ĠâĢ¦']`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …`

**DeepSeek-V4-Flash** — 36 tokens, round-trip ✅
- ids: `[68921, 46, 2271, 96092, 75132, 2570, 16139, 89927, 87219, 109244, 33544, 4687, 11617, 87219, 380, 11698, 20880, 4687, 38915, 34004, 77860, 2726, 2483, 67, 829, 282, 425, 473, 442, 282, 411, 471, 12735, 1294, 16332, 5532]`
- tokens: `['DEC', 'L', 'AR', 'ACIÃĵN', 'ĠUNIVERS', 'AL', 'ĠSO', 'BRE', 'ĠLOS', 'ĠDER', 'ECH', 'OS', 'ĠDE', 'ĠLOS', 'ĠP', 'UE', 'BL', 'OS', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠOn', 'a', 'xt', 'al', 'ab', 'Ġk', 'âĢĻ', 'al', 'Ġan', 'ĠN', 'aciones', 'ĠUn', 'idas', 'ĠâĢ¦']`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …`

**GLM-5.2** — 36 tokens, round-trip ✅
- ids: `[21765, 934, 87942, 64326, 969, 5627, 33, 787, 52341, 422, 41933, 2149, 3126, 3385, 52341, 393, 2230, 33, 37363, 19281, 51877, 11080, 1911, 1913, 706, 50544, 370, 595, 527, 278, 458, 451, 12424, 1230, 16996, 4593]`
- tokens: `['DECL', 'AR', 'ACIÃĵN', 'ĠUNIVERS', 'AL', 'ĠSO', 'B', 'RE', 'ĠLOS', 'ĠD', 'ERE', 'CH', 'OS', 'ĠDE', 'ĠLOS', 'ĠP', 'UE', 'B', 'LOS', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠOn', 'ax', 'tal', 'ab', 'Ġk', 'âĢĻ', 'al', 'Ġan', 'ĠN', 'aciones', 'ĠUn', 'idas', 'ĠâĢ¦']`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …`

**Kimi K2.6** — 40 tokens, round-trip ✅
- ids: `[37289, 1286, 2209, 40, 127924, 45, 11017, 108141, 1334, 9158, 33, 1046, 136595, 522, 23538, 3208, 4110, 12994, 136595, 459, 3887, 33, 95422, 27775, 123744, 28545, 2563, 3282, 1099, 73125, 424, 718, 553, 283, 519, 575, 39901, 1992, 39146, 13673]`
- tokens: `['DECL', 'AR', 'AC', 'I', 'Ãĵ', 'N', 'ĠUN', 'IVERS', 'AL', 'ĠSO', 'B', 'RE', 'ĠLOS', 'ĠD', 'ERE', 'CH', 'OS', 'ĠDE', 'ĠLOS', 'ĠP', 'UE', 'B', 'LOS', 'ĠIND', 'Ãį', 'GEN', 'AS', 'ĠOn', 'ax', 'tal', 'ab', 'Ġk', 'âĢĻ', 'al', 'Ġan', 'ĠN', 'aciones', 'ĠUn', 'idas', 'ĠâĢ¦']`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …`

**NLLB-200** — 41 tokens, round-trip ❌
- ids: `[122, 10510, 248185, 6381, 17681, 248101, 179973, 16297, 12113, 6070, 147054, 45805, 248158, 29162, 62734, 122, 6070, 212800, 6642, 26979, 62734, 121, 8749, 135203, 6642, 19160, 248091, 249957, 248222, 7838, 7846, 16078, 55435, 3064, 8, 3, 41, 111, 150726, 115043] ...`
- tokens: `['▁D', 'EC', 'L', 'AR', 'AC', 'I', 'ÓN', '▁UN', 'IV', 'ER', 'SAL', '▁SO', 'B', 'RE', '▁LOS', '▁D', 'ER', 'ECH', 'OS', '▁DE', '▁LOS', '▁P', 'UE', 'BL', 'OS', '▁IN', 'D', 'Í', 'G', 'EN', 'AS', '▁Ona', 'xta', 'lab', '▁k', '<unk>', 'al', '▁an', '▁Naciones', '▁Unidas'] ...`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k<unk>al an Naciones Uni…`

**ByT5 (pure byte-level)** — 107 tokens, round-trip ✅
- ids: `[71, 72, 70, 79, 68, 85, 68, 70, 76, 198, 150, 81, 35, 88, 81, 76, 89, 72, 85, 86, 68, 79, 35, 86, 82, 69, 85, 72, 35, 79, 82, 86, 35, 71, 72, 85, 72, 70, 75, 82] ...`
- tokens: `['D', 'E', 'C', 'L', 'A', 'R', 'A', 'C', 'I', 'Ã', '\x93', 'N', ' ', 'U', 'N', 'I', 'V', 'E', 'R', 'S', 'A', 'L', ' ', 'S', 'O', 'B', 'R', 'E', ' ', 'L', 'O', 'S', ' ', 'D', 'E', 'R', 'E', 'C', 'H', 'O'] ...`
- decoded: `DECLARACIÓN UNIVERSAL SOBRE LOS DERECHOS DE LOS PUEBLOS INDÍGENAS Onaxtalab k’al an Naciones Unidas …`

---
### nhw — Nahuatl

**Source text (first 100 chars):**
> Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…

**Tachiwin (ours)** — 30 tokens, round-trip ✅
- ids: `[2208, 707, 630, 27589, 39691, 6539, 46627, 1144, 16417, 571, 898, 1854, 573, 7769, 632, 988, 7970, 1043, 61048, 15153, 3981, 606, 2279, 11885, 4935, 599, 674, 35946, 293, 1506]`
- tokens: `['Chi', 'ku', 'as', 'empo', 'aliĠuanĠ', 'majt', 'laktliĠ', 'uanĠ', 'nau', 'it', 'ip', 'ajĠt', 'la', 'ijto', 'li', '.ĠN', 'ochiĠt', 'lan', 'echik', 'ojl', 'tom', 'inĠ', 'kat', 'liĠk', 'ipi', 'aj', 'ax', 'kayotl', ',', 'âĢ¦']`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

**GPT-2** — 49 tokens, round-trip ✅
- ids: `[1925, 28643, 292, 368, 7501, 7344, 334, 272, 16486, 28781, 461, 83, 4528, 334, 272, 299, 559, 270, 541, 1228, 256, 75, 1872, 73, 83, 11106, 13, 1400, 11072, 256, 33533, 354, 12125, 73, 2528, 6351, 479, 265, 4528, 479] ...`
- tokens: `['Ch', 'iku', 'as', 'em', 'po', 'ali', 'Ġu', 'an', 'Ġmaj', 'tl', 'ak', 't', 'li', 'Ġu', 'an', 'Ġn', 'au', 'it', 'ip', 'aj', 'Ġt', 'l', 'ai', 'j', 't', 'oli', '.', 'ĠNo', 'chi', 'Ġt', 'lane', 'ch', 'iko', 'j', 'lt', 'omin', 'Ġk', 'at', 'li', 'Ġk'] ...`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 42 tokens, round-trip ✅
- ids: `[1163, 39342, 300, 22893, 8115, 577, 276, 24906, 11805, 10114, 747, 577, 276, 93562, 275, 575, 1662, 30896, 2192, 58305, 14559, 13, 2360, 14946, 30896, 2194, 331, 1609, 21963, 4937, 8129, 45356, 747, 597, 575, 689, 14858, 74, 352, 354] ...`
- tokens: `['Ch', 'iku', 'as', 'empo', 'ali', ' u', 'an', ' maj', 'tl', 'akt', 'li', ' u', 'an', ' nau', 'it', 'ip', 'aj', ' tl', 'ai', 'jt', 'oli', '.', ' No', 'chi', ' tl', 'ane', 'ch', 'ik', 'oj', 'lt', 'omin', ' kat', 'li', ' k', 'ip', 'ia', 'jax', 'k', 'ay', 'ot'] ...`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

**GPT-4o / GPT-5.x (o200k_base)** — 39 tokens, round-trip ✅
- ids: `[1205, 11169, 288, 11569, 3010, 337, 270, 15575, 15894, 3966, 1307, 337, 270, 27183, 278, 488, 1255, 27741, 66760, 9967, 13, 3004, 12172, 14348, 1986, 332, 507, 6276, 3199, 11487, 9015, 1307, 54938, 31929, 1362, 74, 126325, 75, 69302]`
- tokens: `['Ch', 'iku', 'as', 'empo', 'ali', ' u', 'an', ' maj', 'tl', 'akt', 'li', ' u', 'an', ' nau', 'it', 'ip', 'aj', ' tla', 'ijt', 'oli', '.', ' No', 'chi', ' tl', 'ane', 'ch', 'ik', 'oj', 'lt', 'omin', ' kat', 'li', ' kip', 'iaj', 'ax', 'k', 'ayot', 'l', ',…']`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

**Gemma 4** — 39 tokens, round-trip ✅
- ids: `[1659, 20517, 527, 85613, 3555, 559, 508, 2938, 24709, 6512, 1554, 559, 508, 43397, 509, 760, 1196, 68458, 1389, 35300, 8244, 236761, 2301, 6411, 494, 35158, 138264, 4315, 2792, 9056, 12189, 1554, 111058, 722, 137833, 4763, 557, 236752, 75681]`
- tokens: `['Ch', 'iku', 'as', 'empo', 'ali', '▁u', 'an', '▁maj', 'tl', 'akt', 'li', '▁u', 'an', '▁nau', 'it', 'ip', 'aj', '▁tl', 'ai', 'jt', 'oli', '.', '▁No', 'chi', '▁t', 'lane', 'chik', 'oj', 'lt', 'omin', '▁kat', 'li', '▁kip', 'ia', 'jax', 'kay', 'ot', 'l', ',…']`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

**Meta Muse Glimmer** — 39 tokens, round-trip ✅
- ids: `[1241, 17001, 294, 95811, 3669, 1093, 270, 4571, 16507, 4679, 977, 1093, 270, 33798, 283, 607, 993, 44506, 1128, 19791, 8122, 26, 3318, 9342, 44506, 1820, 177833, 5114, 3245, 6688, 12608, 977, 91199, 35648, 842, 87, 127801, 88, 70411]`
- tokens: `['Ch', 'iku', 'as', 'empo', 'ali', 'Ġu', 'an', 'Ġmaj', 'tl', 'akt', 'li', 'Ġu', 'an', 'Ġnau', 'it', 'ip', 'aj', 'Ġtl', 'ai', 'jt', 'oli', '.', 'ĠNo', 'chi', 'Ġtl', 'ane', 'chik', 'oj', 'lt', 'omin', 'Ġkat', 'li', 'Ġkip', 'iaj', 'ax', 'k', 'ayot', 'l', ',âĢ¦']`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

**Mistral Large 3** — 41 tokens, round-trip ❌
- ids: `[2814, 15636, 1288, 40137, 4077, 6446, 1831, 26082, 1108, 7314, 1978, 1117, 1980, 1786, 1276, 1586, 74165, 2584, 2043, 1116, 8153, 8787, 4561, 1276, 65889, 1331, 1552, 3659, 3234, 1313, 2077, 1269, 7719, 1586, 34731, 2753, 1107, 1417, 1360, 1108] ...`
- tokens: `['Ch', 'iku', 'as', 'empo', 'ali', 'uan', 'ma', 'jt', 'l', 'akt', 'li', 'u', 'ann', 'au', 'it', 'ip', 'ajt', 'la', 'ij', 't', 'oli', '.N', 'och', 'it', 'lane', 'ch', 'ik', 'oj', 'lt', 'om', 'ink', 'at', 'lik', 'ip', 'iaj', 'ax', 'k', 'ay', 'ot', 'l'] ...`
- decoded: `Chikuasempoaliuanmajtlaktliuannauitipajtlaijtoli.Nochitlanechikojltominkatlikipiajaxkayotl,`

**Qwen3.8** — 41 tokens, round-trip ✅
- ids: `[1106, 36974, 299, 21429, 7705, 560, 276, 23205, 11212, 9619, 719, 560, 276, 89270, 275, 558, 1573, 28822, 2075, 55290, 13817, 13, 2233, 14183, 28822, 2077, 329, 1524, 20612, 4677, 7719, 42786, 719, 203744, 667, 14100, 74, 347, 349, 75] ...`
- tokens: `['Ch', 'iku', 'as', 'empo', 'ali', 'Ġu', 'an', 'Ġmaj', 'tl', 'akt', 'li', 'Ġu', 'an', 'Ġnau', 'it', 'ip', 'aj', 'Ġtl', 'ai', 'jt', 'oli', '.', 'ĠNo', 'chi', 'Ġtl', 'ane', 'ch', 'ik', 'oj', 'lt', 'omin', 'Ġkat', 'li', 'Ġkip', 'ia', 'jax', 'k', 'ay', 'ot', 'l'] ...`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[2425, 16251, 306, 93729, 6457, 549, 276, 19603, 50060, 10800, 2198, 549, 276, 41200, 279, 632, 1587, 259, 4558, 2047, 86, 11898, 16, 3011, 11540, 99481, 2561, 348, 635, 9688, 6306, 6031, 41022, 2198, 473, 632, 601, 76, 1325, 77] ...`
- tokens: `['Ch', 'iku', 'as', 'empo', 'ali', 'Ġu', 'an', 'Ġmaj', 'tl', 'akt', 'li', 'Ġu', 'an', 'Ġnau', 'it', 'ip', 'aj', 'Ġt', 'la', 'ij', 't', 'oli', '.', 'ĠNo', 'chi', 'Ġtl', 'ane', 'ch', 'ik', 'oj', 'lt', 'omin', 'Ġkat', 'li', 'Ġk', 'ip', 'ia', 'j', 'ax', 'k'] ...`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

**GLM-5.2** — 42 tokens, round-trip ✅
- ids: `[1143, 38038, 300, 22059, 7955, 575, 276, 23886, 11539, 9908, 742, 575, 276, 91685, 275, 573, 1630, 29681, 2143, 56820, 14215, 13, 2308, 14594, 29681, 2145, 331, 1579, 21217, 4832, 7969, 44000, 742, 595, 573, 685, 14508, 74, 352, 354] ...`
- tokens: `['Ch', 'iku', 'as', 'empo', 'ali', 'Ġu', 'an', 'Ġmaj', 'tl', 'akt', 'li', 'Ġu', 'an', 'Ġnau', 'it', 'ip', 'aj', 'Ġtl', 'ai', 'jt', 'oli', '.', 'ĠNo', 'chi', 'Ġtl', 'ane', 'ch', 'ik', 'oj', 'lt', 'omin', 'Ġkat', 'li', 'Ġk', 'ip', 'ia', 'jax', 'k', 'ay', 'ot'] ...`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

**Kimi K2.6** — 42 tokens, round-trip ✅
- ids: `[1663, 39677, 314, 74389, 10967, 389, 279, 30141, 13941, 26064, 2504, 389, 279, 150649, 277, 699, 2835, 54080, 3217, 59425, 19504, 13, 4415, 24671, 258, 52653, 409, 2046, 6386, 5249, 13683, 48753, 2504, 718, 699, 985, 41521, 74, 385, 114071] ...`
- tokens: `['Ch', 'iku', 'as', 'empo', 'ali', 'Ġu', 'an', 'Ġmaj', 'tl', 'akt', 'li', 'Ġu', 'an', 'Ġnau', 'it', 'ip', 'aj', 'Ġtl', 'ai', 'jt', 'oli', '.', 'ĠNo', 'chi', 'Ġt', 'lane', 'ch', 'ik', 'oj', 'lt', 'omin', 'Ġkat', 'li', 'Ġk', 'ip', 'ia', 'jax', 'k', 'ay', 'otl'] ...`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

**NLLB-200** — 39 tokens, round-trip ❌
- ids: `[852, 1421, 32, 14852, 739, 78, 4, 5478, 248065, 1626, 248065, 25, 78, 4, 8414, 470, 13095, 2641, 11305, 208, 25, 248075, 1135, 981, 2271, 370, 65, 160850, 21759, 21160, 1174, 25, 337, 24436, 197, 248153, 14912, 113174, 23877]`
- tokens: `['▁Ch', 'iku', 'as', 'empo', 'ali', '▁u', 'an', '▁maj', 't', 'lak', 't', 'li', '▁u', 'an', '▁nau', 'iti', 'paj', '▁tla', 'ij', 'to', 'li', '.', '▁No', 'chi', '▁tl', 'ane', 'ch', 'ikoj', 'lt', 'omin', '▁kat', 'li', '▁ki', 'pia', 'ja', 'x', 'kay', 'otl', ',...']`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[70, 107, 108, 110, 120, 100, 118, 104, 112, 115, 114, 100, 111, 108, 35, 120, 100, 113, 35, 112, 100, 109, 119, 111, 100, 110, 119, 111, 108, 35, 120, 100, 113, 35, 113, 100, 120, 108, 119, 108] ...`
- tokens: `['C', 'h', 'i', 'k', 'u', 'a', 's', 'e', 'm', 'p', 'o', 'a', 'l', 'i', ' ', 'u', 'a', 'n', ' ', 'm', 'a', 'j', 't', 'l', 'a', 'k', 't', 'l', 'i', ' ', 'u', 'a', 'n', ' ', 'n', 'a', 'u', 'i', 't', 'i'] ...`
- decoded: `Chikuasempoali uan majtlaktli uan nauitipaj tlaijtoli. Nochi tlanechikojltomin katli kipiajaxkayotl,…`

---
### nhy — Nāhuatlahtōlli

**Source text (first 100 chars):**
> Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…

**Tachiwin (ours)** — 32 tokens, round-trip ✅
- ids: `[60252, 3262, 2365, 3020, 39147, 553, 25266, 19863, 20715, 13902, 3652, 635, 4816, 13360, 5818, 15747, 13110, 13481, 2029, 2967, 6524, 1765, 14774, 28335, 4232, 20079, 1554, 1046, 10770, 1504, 1409, 1506]`
- tokens: `['Yej', 'Ġki', 'ijt', 'ojĠ', 'altepet', 'al', 'nech', 'kol', 'ĠigaĠ', 'itat', 'kin', 'em', 'ilis', 'mejĠ', 'altep', 'emel', 'aâĢĻt', 'ajtol', 'mej', 'ĠDE', 'CL', 'AR', 'ACIÃĵN', 'ĠUN', 'IV', 'ERS', 'AL', 'ĠS', 'OB', 'RE', 'ĠL', 'âĢ¦']`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…`

**GPT-2** — 51 tokens, round-trip ✅
- ids: `[35543, 73, 47748, 2926, 1462, 73, 5988, 538, 316, 282, 710, 354, 74, 349, 220, 13827, 340, 265, 5116, 368, 346, 1042, 68, 73, 5988, 538, 368, 10304, 447, 247, 83, 1228, 83, 349, 1326, 73, 27196, 43, 1503, 2246] ...`
- tokens: `['Ye', 'j', 'Ġki', 'ij', 'to', 'j', 'Ġalt', 'ep', 'et', 'al', 'ne', 'ch', 'k', 'ol', 'Ġ', 'iga', 'Ġit', 'at', 'kin', 'em', 'il', 'ism', 'e', 'j', 'Ġalt', 'ep', 'em', 'ela', 'âĢ', 'Ļ', 't', 'aj', 't', 'ol', 'me', 'j', 'ĠDEC', 'L', 'AR', 'AC'] ...`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 40 tokens, round-trip ✅
- ids: `[56, 36568, 20548, 3251, 998, 73, 45008, 7005, 278, 818, 36996, 337, 220, 16960, 433, 266, 8148, 336, 321, 2191, 36568, 45008, 79, 336, 8458, 1431, 1662, 21220, 2727, 73, 43060, 946, 89775, 65899, 984, 5745, 33, 793, 445, 1981]`
- tokens: `['Y', 'ej', ' ki', 'ij', 'to', 'j', ' alte', 'pet', 'al', 'ne', 'chk', 'ol', ' ', 'iga', ' it', 'at', 'kin', 'em', 'il', 'ism', 'ej', ' alte', 'p', 'em', 'ela', '’t', 'aj', 'tol', 'me', 'j', ' DECL', 'AR', 'ACIÓN', ' UNIVERS', 'AL', ' SO', 'B', 'RE', ' L', '…']`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…`

**GPT-4o / GPT-5.x (o200k_base)** — 35 tokens, round-trip ✅
- ids: `[56, 11497, 3314, 681, 115541, 51195, 9456, 141825, 332, 18171, 89838, 480, 266, 6342, 347, 311, 15305, 73, 434, 46794, 347, 2717, 1573, 1255, 36618, 1047, 73, 99239, 1312, 55801, 107221, 1483, 159744, 451, 1131]`
- tokens: `['Y', 'ej', ' ki', 'ij', 'toj', ' alte', 'pet', 'alne', 'ch', 'kol', ' iga', ' it', 'at', 'kin', 'em', 'il', 'isme', 'j', ' al', 'tep', 'em', 'ela', '’t', 'aj', 'tol', 'me', 'j', ' DECL', 'AR', 'ACIÓN', ' UNIVERS', 'AL', ' SOBRE', ' L', '…']`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…`

**Gemma 4** — 35 tokens, round-trip ✅
- ids: `[236874, 16308, 5579, 1636, 109352, 53372, 7043, 120537, 574, 19557, 158317, 625, 502, 5961, 581, 543, 19129, 236804, 53372, 86168, 4634, 236858, 66316, 22361, 1336, 236804, 190228, 1425, 61282, 153499, 1565, 164030, 1357, 639, 237064]`
- tokens: `['Y', 'ej', '▁ki', 'ij', 'toj', '▁alte', 'pet', 'alne', 'ch', 'kol', '▁iga', '▁it', 'at', 'kin', 'em', 'il', 'isme', 'j', '▁alte', 'pem', 'ela', '’', 'taj', 'tol', 'me', 'j', '▁DECL', 'AR', 'ACIÓN', '▁UNIVERS', 'AL', '▁SOB', 'RE', '▁L', '…']`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…`

**Meta Muse Glimmer** — 33 tokens, round-trip ✅
- ids: `[69, 11254, 7829, 1170, 143288, 34733, 8668, 63417, 334, 15922, 174794, 536, 265, 5924, 123073, 13698, 86, 34733, 122031, 3670, 2705, 993, 43385, 1099, 86, 169085, 1281, 47500, 67470, 1294, 144740, 432, 1456]`
- tokens: `['Y', 'ej', 'Ġki', 'ij', 'toj', 'Ġalte', 'pet', 'alne', 'ch', 'kol', 'Ġiga', 'Ġit', 'at', 'kin', 'emil', 'isme', 'j', 'Ġalte', 'pem', 'ela', 'âĢĻt', 'aj', 'tol', 'me', 'j', 'ĠDECL', 'AR', 'ACIÃĵN', 'ĠUNIVERS', 'AL', 'ĠSOBRE', 'ĠL', 'âĢ¦']`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…`

**Mistral Large 3** — 42 tokens, round-trip ❌
- ids: `[1089, 9472, 3757, 2043, 1611, 20812, 1400, 13127, 111220, 1331, 16468, 1351, 1861, 1269, 7533, 1356, 1318, 8735, 20812, 75573, 1356, 1299, 1633, 26082, 1336, 1804, 1106, 5088, 8534, 3905, 5193, 1073, 1211, 1078, 8929, 6217, 17961, 4286, 19124, 1066] ...`
- tokens: `['Y', 'ej', 'ki', 'ij', 'to', 'jal', 'te', 'pet', 'alne', 'ch', 'kol', 'ig', 'ait', 'at', 'kin', 'em', 'il', 'isme', 'jal', 'tep', 'em', 'el', 'ata', 'jt', 'ol', 'me', 'j', 'DE', 'CL', 'AR', 'AC', 'I', 'Ó', 'N', 'UN', 'IV', 'ERS', 'AL', 'SO', 'B'] ...`
- decoded: `YejkiijtojaltepetalnechkoligaitatkinemilismejaltepemelatajtolmejDECLARACIÓNUNIVERSALSOBREL`

**Qwen3.8** — 34 tokens, round-trip ✅
- ids: `[56, 34295, 19345, 3071, 194210, 42456, 6648, 177823, 34706, 335, 220, 16063, 424, 266, 7738, 334, 319, 2074, 34295, 42456, 210811, 8036, 1357, 1573, 19951, 221149, 40573, 905, 85622, 62606, 939, 197958, 436, 1873]`
- tokens: `['Y', 'ej', 'Ġki', 'ij', 'toj', 'Ġalte', 'pet', 'alne', 'chk', 'ol', 'Ġ', 'iga', 'Ġit', 'at', 'kin', 'em', 'il', 'ism', 'ej', 'Ġalte', 'pem', 'ela', 'âĢĻt', 'aj', 'tol', 'mej', 'ĠDECL', 'AR', 'ACIÃĵN', 'ĠUNIVERS', 'AL', 'ĠSOBRE', 'ĠL', 'âĢ¦']`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…`

**DeepSeek-V4-Flash** — 41 tokens, round-trip ✅
- ids: `[59, 21946, 26191, 2047, 1495, 76, 99509, 10698, 282, 803, 348, 25947, 223, 16214, 436, 268, 8705, 381, 321, 18446, 76, 423, 58903, 381, 7705, 442, 86, 1587, 99263, 2083, 76, 41531, 46, 2271, 96092, 75132, 2570, 16139, 89927, 462] ...`
- tokens: `['Y', 'ej', 'Ġki', 'ij', 'to', 'j', 'Ġalte', 'pet', 'al', 'ne', 'ch', 'kol', 'Ġ', 'iga', 'Ġit', 'at', 'kin', 'em', 'il', 'isme', 'j', 'Ġal', 'tep', 'em', 'ela', 'âĢĻ', 't', 'aj', 'tol', 'me', 'j', 'ĠDEC', 'L', 'AR', 'ACIÃĵN', 'ĠUNIVERS', 'AL', 'ĠSO', 'BRE', 'ĠL'] ...`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…`

**GLM-5.2** — 39 tokens, round-trip ✅
- ids: `[56, 35292, 19915, 3172, 983, 73, 43657, 6862, 138781, 35717, 337, 220, 16535, 432, 266, 7988, 336, 321, 2142, 35292, 43657, 79, 336, 8293, 1405, 1630, 20533, 2660, 73, 41723, 934, 87942, 64326, 969, 5627, 33, 787, 444, 1940]`
- tokens: `['Y', 'ej', 'Ġki', 'ij', 'to', 'j', 'Ġalte', 'pet', 'alne', 'chk', 'ol', 'Ġ', 'iga', 'Ġit', 'at', 'kin', 'em', 'il', 'ism', 'ej', 'Ġalte', 'p', 'em', 'ela', 'âĢĻt', 'aj', 'tol', 'me', 'j', 'ĠDECL', 'AR', 'ACIÃĵN', 'ĠUNIVERS', 'AL', 'ĠSO', 'B', 'RE', 'ĠL', 'âĢ¦']`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…`

**Kimi K2.6** — 45 tokens, round-trip ✅
- ids: `[56, 42006, 29410, 3694, 1753, 73, 499, 1027, 11106, 283, 1419, 409, 59433, 220, 19595, 483, 266, 11689, 426, 71009, 3185, 73, 499, 1027, 133768, 16147, 1639, 2835, 41704, 3185, 73, 45236, 1286, 2209, 40, 127924, 45, 11017, 108141, 1334] ...`
- tokens: `['Y', 'ej', 'Ġki', 'ij', 'to', 'j', 'Ġal', 'te', 'pet', 'al', 'ne', 'ch', 'kol', 'Ġ', 'iga', 'Ġit', 'at', 'kin', 'em', 'ilis', 'me', 'j', 'Ġal', 'te', 'pem', 'ela', 'âĢĻt', 'aj', 'tol', 'me', 'j', 'ĠDECL', 'AR', 'AC', 'I', 'Ãĵ', 'N', 'ĠUN', 'IVERS', 'AL'] ...`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…`

**NLLB-200** — 41 tokens, round-trip ❌
- ids: `[1204, 248086, 337, 11305, 9416, 64313, 3226, 36696, 65, 8275, 18133, 237252, 1812, 64, 73, 14688, 248086, 235, 58726, 193986, 3, 71, 5718, 93, 242542, 122, 10510, 248185, 6381, 17681, 248101, 179973, 16297, 12113, 6070, 147054, 45805, 248158, 29162, 155] ...`
- tokens: `['▁Ye', 'j', '▁ki', 'ij', 'toj', '▁alte', 'pet', 'alne', 'ch', 'kol', '▁iga', '▁itat', 'kin', 'em', 'il', 'isme', 'j', '▁al', 'tep', 'emela', '<unk>', 'ta', 'jt', 'ol', 'mej', '▁D', 'EC', 'L', 'AR', 'AC', 'I', 'ÓN', '▁UN', 'IV', 'ER', 'SAL', '▁SO', 'B', 'RE', '▁L'] ...`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela<unk>tajtolmej DECLARACIÓN UNIVERSAL SOB…`

**ByT5 (pure byte-level)** — 106 tokens, round-trip ✅
- ids: `[92, 104, 109, 35, 110, 108, 108, 109, 119, 114, 109, 35, 100, 111, 119, 104, 115, 104, 119, 100, 111, 113, 104, 102, 107, 110, 114, 111, 35, 108, 106, 100, 35, 108, 119, 100, 119, 110, 108, 113] ...`
- tokens: `['Y', 'e', 'j', ' ', 'k', 'i', 'i', 'j', 't', 'o', 'j', ' ', 'a', 'l', 't', 'e', 'p', 'e', 't', 'a', 'l', 'n', 'e', 'c', 'h', 'k', 'o', 'l', ' ', 'i', 'g', 'a', ' ', 'i', 't', 'a', 't', 'k', 'i', 'n'] ...`
- decoded: `Yej kiijtoj altepetalnechkol iga itatkinemilismej altepemela’tajtolmej DECLARACIÓN UNIVERSAL SOBRE L…`

---
### nsu — Nahuatl, Nahuatlajtoli

**Source text (first 100 chars):**
> Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…

**Tachiwin (ours)** — 30 tokens, round-trip ✅
- ids: `[11736, 19891, 543, 1301, 3118, 642, 1094, 952, 1292, 1121, 4946, 43010, 611, 1146, 26044, 2819, 6849, 38328, 3560, 18744, 17128, 552, 2219, 11526, 1536, 5489, 1612, 30381, 13960, 1506]`
- tokens: `['Xik', 'ijkuil', 'oĠ', 'Â¡', 'panĠ', 'mo', 'ama', 'uĠt', 'lenĠ', 'te', 'chix', 'nextili', 'aĠn', 'inĠt', 'laix', 'ko', 'ixk', 'opin', 'aliĠ', 'iu', 'aĠxik', 'in', 'mil', 'iĠmo', 'tla', 'machti', 'lik', 'niu', 'a.ĠX', 'âĢ¦']`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

**GPT-2** — 44 tokens, round-trip ✅
- ids: `[55, 1134, 2926, 23063, 18526, 1587, 94, 6839, 6941, 321, 559, 256, 11925, 7261, 844, 19545, 17517, 13462, 256, 5031, 844, 7204, 844, 74, 404, 1292, 72, 1312, 6413, 2124, 1134, 259, 76, 2403, 2369, 2543, 19725, 346, 1134, 8461] ...`
- tokens: `['X', 'ik', 'ij', 'ku', 'ilo', 'ĠÂ', '¡', 'pan', 'Ġmo', 'am', 'au', 'Ġt', 'len', 'Ġtech', 'ix', 'next', 'ilia', 'Ġnin', 'Ġt', 'la', 'ix', 'ko', 'ix', 'k', 'op', 'inal', 'i', 'Ġi', 'ua', 'Ġx', 'ik', 'in', 'm', 'ili', 'Ġmot', 'lam', 'acht', 'il', 'ik', 'ni'] ...`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 42 tokens, round-trip ✅
- ids: `[55, 1609, 3251, 12407, 18536, 49913, 857, 4647, 309, 2933, 259, 2963, 13312, 953, 3684, 25045, 20120, 259, 4355, 953, 9509, 953, 84698, 992, 72, 602, 4381, 865, 1609, 258, 76, 4008, 3937, 24705, 613, 1678, 1609, 7907, 4381, 13] ...`
- tokens: `['X', 'ik', 'ij', 'ku', 'ilo', ' ¡', 'pan', ' mo', 'am', 'au', ' t', 'len', ' tech', 'ix', 'next', 'ilia', ' nin', ' t', 'la', 'ix', 'ko', 'ix', 'kop', 'inal', 'i', ' i', 'ua', ' x', 'ik', 'in', 'm', 'ili', ' mot', 'lam', 'ach', 'til', 'ik', 'ni', 'ua', '.'] ...`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

**GPT-4o / GPT-5.x (o200k_base)** — 38 tokens, round-trip ✅
- ids: `[55, 507, 2852, 2726, 78, 24414, 13216, 2093, 173132, 260, 3303, 6705, 1128, 7311, 27640, 30811, 27741, 1128, 3593, 1128, 38784, 168152, 575, 2425, 1215, 20231, 76, 2751, 3598, 6797, 678, 1502, 507, 1906, 2425, 13, 2127, 1131]`
- tokens: `['X', 'ik', 'ijk', 'uil', 'o', ' ¡', 'pan', ' mo', 'amau', ' t', 'len', ' tech', 'ix', 'next', 'ilia', ' nin', ' tla', 'ix', 'ko', 'ix', 'kop', 'inali', ' i', 'ua', ' x', 'ikin', 'm', 'ili', ' mot', 'lam', 'ach', 'til', 'ik', 'ni', 'ua', '.', ' X', '…']`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

**Gemma 4** — 38 tokens, round-trip ✅
- ids: `[236917, 727, 1636, 4581, 11148, 21764, 3842, 3152, 546, 826, 494, 3469, 14896, 1205, 4874, 24129, 17314, 184863, 1205, 3799, 1205, 47187, 224233, 858, 3271, 1123, 55419, 236757, 2520, 2417, 6030, 6314, 35251, 3598, 3271, 236761, 1684, 237064]`
- tokens: `['X', 'ik', 'ij', 'ku', 'ilo', '▁¡', 'pan', '▁mo', 'am', 'au', '▁t', 'len', '▁tech', 'ix', 'next', 'ilia', '▁nin', '▁tla', 'ix', 'ko', 'ix', 'kop', 'inali', '▁i', 'ua', '▁x', 'ikin', 'm', 'ili', '▁mot', 'lam', 'acht', 'ilik', 'ni', 'ua', '.', '▁X', '…']`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[68, 558, 1170, 3564, 12480, 28754, 15653, 2607, 316, 1072, 260, 3370, 28196, 1057, 4011, 28457, 11098, 79175, 1057, 3389, 1057, 42732, 1041, 85, 597, 2563, 831, 38018, 89, 3770, 3202, 6663, 680, 2336, 558, 1690, 2563, 26, 1475, 1456]`
- tokens: `['X', 'ik', 'ij', 'ku', 'ilo', 'ĠÂ¡', 'pan', 'Ġmo', 'am', 'au', 'Ġt', 'len', 'Ġtech', 'ix', 'next', 'ilia', 'Ġnin', 'Ġtla', 'ix', 'ko', 'ix', 'kop', 'inal', 'i', 'Ġi', 'ua', 'Ġx', 'ikin', 'm', 'ili', 'Ġmot', 'lam', 'ach', 'til', 'ik', 'ni', 'ua', '.', 'ĠX', 'âĢ¦']`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

**Mistral Large 3** — 37 tokens, round-trip ❌
- ids: `[1088, 1552, 2043, 4106, 9790, 1161, 6318, 5464, 1325, 2482, 1108, 2264, 1331, 2111, 6651, 41607, 1594, 2584, 2111, 3505, 2111, 32487, 1912, 4743, 1117, 2753, 71625, 54120, 1329, 1360, 5722, 1664, 2676, 1552, 2729, 4037, 23059]`
- tokens: `['X', 'ik', 'ij', 'ku', 'ilo', '¡', 'pan', 'mo', 'am', 'aut', 'l', 'ente', 'ch', 'ix', 'next', 'ilian', 'int', 'la', 'ix', 'ko', 'ix', 'kop', 'inal', 'ii', 'u', 'ax', 'ikin', 'mil', 'im', 'ot', 'lam', 'ach', 'til', 'ik', 'ni', 'ua', '.X']`
- decoded: `Xikijkuilo¡panmoamautlentechixnextilianintlaixkoixkopinaliiuaxikinmilimotlamachtilikniua.X`

**Qwen3.8** — 41 tokens, round-trip ✅
- ids: `[55, 1524, 3071, 11788, 17506, 47180, 822, 4396, 308, 2770, 259, 2798, 12641, 911, 3480, 23324, 18953, 259, 4120, 911, 9048, 911, 80715, 946, 72, 585, 4144, 830, 173456, 76, 3789, 3724, 23027, 595, 1589, 1524, 7505, 4144, 13, 1543] ...`
- tokens: `['X', 'ik', 'ij', 'ku', 'ilo', 'ĠÂ¡', 'pan', 'Ġmo', 'am', 'au', 'Ġt', 'len', 'Ġtech', 'ix', 'next', 'ilia', 'Ġnin', 'Ġt', 'la', 'ix', 'ko', 'ix', 'kop', 'inal', 'i', 'Ġi', 'ua', 'Ġx', 'ikin', 'm', 'ili', 'Ġmot', 'lam', 'ach', 'til', 'ik', 'ni', 'ua', '.', 'ĠX'] ...`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

**DeepSeek-V4-Flash** — 41 tokens, round-trip ✅
- ids: `[58, 635, 2047, 6648, 21360, 54907, 5878, 4698, 356, 1751, 259, 6321, 21351, 1423, 6695, 24523, 9024, 259, 4558, 1423, 5483, 1423, 81641, 1534, 75, 1008, 5207, 1527, 72511, 79, 3421, 3358, 7731, 756, 13433, 635, 5787, 5207, 16, 2137] ...`
- tokens: `['X', 'ik', 'ij', 'ku', 'ilo', 'ĠÂ¡', 'pan', 'Ġmo', 'am', 'au', 'Ġt', 'len', 'Ġtech', 'ix', 'next', 'ilia', 'Ġnin', 'Ġt', 'la', 'ix', 'ko', 'ix', 'kop', 'inal', 'i', 'Ġi', 'ua', 'Ġx', 'ikin', 'm', 'ili', 'Ġmot', 'lam', 'ach', 'til', 'ik', 'ni', 'ua', '.', 'ĠX'] ...`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

**GLM-5.2** — 42 tokens, round-trip ✅
- ids: `[55, 1579, 3172, 12127, 18017, 48507, 848, 4544, 309, 2863, 259, 2892, 13007, 941, 3600, 24010, 19513, 259, 4260, 941, 9322, 941, 82908, 977, 72, 600, 4284, 856, 1579, 258, 76, 3921, 3852, 23705, 610, 1646, 1579, 7751, 4284, 13] ...`
- tokens: `['X', 'ik', 'ij', 'ku', 'ilo', 'ĠÂ¡', 'pan', 'Ġmo', 'am', 'au', 'Ġt', 'len', 'Ġtech', 'ix', 'next', 'ilia', 'Ġnin', 'Ġt', 'la', 'ix', 'ko', 'ix', 'kop', 'inal', 'i', 'Ġi', 'ua', 'Ġx', 'ik', 'in', 'm', 'ili', 'Ġmot', 'lam', 'ach', 'til', 'ik', 'ni', 'ua', '.'] ...`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

**Kimi K2.6** — 40 tokens, round-trip ✅
- ids: `[55, 2046, 3694, 15759, 31207, 155248, 12892, 11738, 336, 1187, 258, 5345, 19121, 1274, 7964, 47074, 88870, 258, 7288, 1274, 13085, 1274, 129486, 1483, 72, 1032, 6972, 1288, 110360, 76, 5585, 5622, 14141, 21569, 75736, 8746, 6972, 13, 2652, 4635]`
- tokens: `['X', 'ik', 'ij', 'ku', 'ilo', 'ĠÂ¡', 'pan', 'Ġmo', 'am', 'au', 'Ġt', 'len', 'Ġtech', 'ix', 'next', 'ilia', 'Ġnin', 'Ġt', 'la', 'ix', 'ko', 'ix', 'kop', 'inal', 'i', 'Ġi', 'ua', 'Ġx', 'ikin', 'm', 'ili', 'Ġmot', 'lam', 'acht', 'ilik', 'ni', 'ua', '.', 'ĠX', 'âĢ¦']`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

**NLLB-200** — 38 tokens, round-trip ❌
- ids: `[1158, 947, 248086, 203, 1382, 8886, 809, 316, 160336, 2271, 11, 172, 981, 248153, 274, 248153, 54, 1071, 3388, 2641, 2538, 353, 2538, 17367, 21512, 30, 253, 240000, 165222, 1854, 3919, 65, 54, 75916, 253, 248075, 1158, 284]`
- tokens: `['▁X', 'iki', 'j', 'ku', 'ilo', '▁¡', 'pan', '▁mo', 'amau', '▁tl', 'en', '▁te', 'chi', 'x', 'ne', 'x', 'ti', 'lia', '▁nin', '▁tla', 'ix', 'ko', 'ix', 'kop', 'inali', '▁i', 'ua', '▁xikin', 'mili', '▁mot', 'lama', 'ch', 'ti', 'likni', 'ua', '.', '▁X', '...']`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

**ByT5 (pure byte-level)** — 104 tokens, round-trip ✅
- ids: `[91, 108, 110, 108, 109, 110, 120, 108, 111, 114, 35, 197, 164, 115, 100, 113, 35, 112, 114, 100, 112, 100, 120, 35, 119, 111, 104, 113, 35, 119, 104, 102, 107, 108, 123, 113, 104, 123, 119, 108] ...`
- tokens: `['X', 'i', 'k', 'i', 'j', 'k', 'u', 'i', 'l', 'o', ' ', 'Â', '¡', 'p', 'a', 'n', ' ', 'm', 'o', 'a', 'm', 'a', 'u', ' ', 't', 'l', 'e', 'n', ' ', 't', 'e', 'c', 'h', 'i', 'x', 'n', 'e', 'x', 't', 'i'] ...`
- decoded: `Xikijkuilo ¡pan moamau tlen techixnextilia nin tlaixkoixkopinali iua xikinmili motlamachtilikniua. X…`

---
### ncj — Mexicatl

**Source text (first 100 chars):**
> 3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…

**Tachiwin (ours)** — 29 tokens, round-trip ✅
- ids: `[1539, 338, 14992, 26044, 1174, 20736, 14809, 20240, 1144, 1146, 36147, 16808, 697, 1174, 4286, 10953, 1332, 20993, 283, 14809, 649, 4359, 54509, 9353, 644, 858, 761, 283, 1506]`
- tokens: `['3Ġ', 'Y', 'eyiĠt', 'laix', 'po', 'alistliĠ', 'InĠt', 'laliĠ', 'uanĠ', 'inĠt', 'lakatlĠ', 'Tla', 'ix', 'po', 'ual', 'kaĠk', 'alak', 'ilistliĠ', '"', 'InĠt', 'ot', 'ots', 'intliĠ', 'itok', 'aĠt', "o'", 'yo', '"', 'âĢ¦']`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

**GPT-2** — 46 tokens, round-trip ✅
- ids: `[18, 575, 2959, 72, 256, 5031, 844, 7501, 49845, 4528, 554, 256, 75, 7344, 334, 272, 287, 256, 75, 461, 25864, 309, 5031, 844, 79, 280, 971, 64, 479, 282, 461, 346, 396, 4528, 366, 818, 2006, 1747, 600, 4528] ...`
- tokens: `['3', 'ĠY', 'ey', 'i', 'Ġt', 'la', 'ix', 'po', 'alist', 'li', 'ĠIn', 'Ġt', 'l', 'ali', 'Ġu', 'an', 'Ġin', 'Ġt', 'l', 'ak', 'atl', 'ĠT', 'la', 'ix', 'p', 'ou', 'alk', 'a', 'Ġk', 'al', 'ak', 'il', 'ist', 'li', 'Ġ"', 'In', 'Ġtot', 'ots', 'int', 'li'] ...`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 44 tokens, round-trip ✅
- ids: `[18, 816, 1216, 72, 259, 4355, 953, 5481, 54172, 747, 763, 30896, 8115, 577, 276, 304, 30896, 587, 60435, 350, 4355, 953, 79, 283, 1727, 64, 36454, 587, 321, 380, 747, 330, 644, 2458, 2469, 396, 747, 433, 31866, 311] ...`
- tokens: `['3', ' Y', 'ey', 'i', ' t', 'la', 'ix', 'po', 'alist', 'li', ' In', ' tl', 'ali', ' u', 'an', ' in', ' tl', 'ak', 'atl', ' T', 'la', 'ix', 'p', 'ou', 'alk', 'a', ' kal', 'ak', 'il', 'ist', 'li', ' "', 'In', ' tot', 'ots', 'int', 'li', ' it', 'oka', ' to'] ...`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

**GPT-4o / GPT-5.x (o200k_base)** — 40 tokens, round-trip ✅
- ids: `[18, 865, 33468, 27741, 1128, 2519, 106280, 1307, 730, 14348, 3010, 337, 270, 306, 14348, 23101, 75, 353, 1675, 1128, 79, 283, 48207, 9933, 422, 135310, 1307, 392, 637, 2417, 2677, 491, 1307, 480, 10615, 316, 6, 4925, 1, 1131]`
- tokens: `['3', ' Y', 'eyi', ' tla', 'ix', 'po', 'alist', 'li', ' In', ' tl', 'ali', ' u', 'an', ' in', ' tl', 'akat', 'l', ' T', 'la', 'ix', 'p', 'ou', 'alka', ' kal', 'ak', 'ilist', 'li', ' "', 'In', ' tot', 'ots', 'int', 'li', ' it', 'oka', ' to', "'", 'yo', '"', '…']`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

**Gemma 4** — 39 tokens, round-trip ✅
- ids: `[236800, 895, 53582, 184863, 1205, 2661, 119650, 1554, 799, 68458, 3555, 559, 508, 528, 226306, 57003, 558, 2149, 1205, 158085, 96029, 12128, 628, 543, 617, 1554, 623, 902, 2210, 1498, 720, 1554, 625, 16998, 531, 236789, 9671, 236775, 237064]`
- tokens: `['3', '▁Y', 'eyi', '▁tla', 'ix', 'po', 'alist', 'li', '▁In', '▁tl', 'ali', '▁u', 'an', '▁in', '▁tlak', 'atl', '▁T', 'la', 'ix', 'pou', 'alka', '▁kal', 'ak', 'il', 'ist', 'li', '▁"', 'In', '▁tot', 'ots', 'int', 'li', '▁it', 'oka', '▁to', "'", 'yo', '"', '…']`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

**Meta Muse Glimmer** — 38 tokens, round-trip ✅
- ids: `[31, 939, 48717, 79175, 1057, 1845, 120405, 977, 608, 44506, 3669, 1093, 270, 310, 116153, 64759, 350, 1717, 1057, 92, 474, 177977, 11048, 447, 149363, 977, 392, 592, 9921, 3347, 490, 977, 536, 17957, 328, 19, 13021, 159051]`
- tokens: `['3', 'ĠY', 'eyi', 'Ġtla', 'ix', 'po', 'alist', 'li', 'ĠIn', 'Ġtl', 'ali', 'Ġu', 'an', 'Ġin', 'Ġtlak', 'atl', 'ĠT', 'la', 'ix', 'p', 'ou', 'alka', 'Ġkal', 'ak', 'ilist', 'li', 'Ġ"', 'In', 'Ġtot', 'ots', 'int', 'li', 'Ġit', 'oka', 'Ġto', "'", 'yo', '"âĢ¦']`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

**Mistral Large 3** — 41 tokens, round-trip ❌
- ids: `[1051, 1089, 3566, 1276, 2584, 2111, 2531, 1279, 1416, 1978, 5248, 1108, 4077, 6446, 1594, 1108, 25940, 1108, 1084, 2584, 2111, 1112, 1305, 3396, 1489, 90372, 1318, 1416, 1978, 1034, 5248, 1360, 3862, 1594, 1978, 1276, 1662, 2696, 1039, 13504] ...`
- tokens: `['3', 'Y', 'ey', 'it', 'la', 'ix', 'po', 'al', 'ist', 'li', 'Int', 'l', 'ali', 'uan', 'int', 'l', 'akat', 'l', 'T', 'la', 'ix', 'p', 'ou', 'alk', 'ak', 'alak', 'il', 'ist', 'li', '"', 'Int', 'ot', 'ots', 'int', 'li', 'it', 'ok', 'ato', "'", 'yo'] ...`
- decoded: `3YeyitlaixpoalistliIntlaliuanintlakatlTlaixpoualkakalakilistli"Intototsintliitokato'yo"`

**Qwen3.8** — 43 tokens, round-trip ✅
- ids: `[18, 783, 1155, 72, 259, 4120, 911, 5200, 51290, 719, 733, 28822, 7705, 560, 276, 303, 28822, 570, 57331, 345, 4120, 911, 79, 282, 1632, 64, 34183, 160529, 375, 719, 328, 623, 2322, 2333, 390, 719, 424, 29761, 310, 6] ...`
- tokens: `['3', 'ĠY', 'ey', 'i', 'Ġt', 'la', 'ix', 'po', 'alist', 'li', 'ĠIn', 'Ġtl', 'ali', 'Ġu', 'an', 'Ġin', 'Ġtl', 'ak', 'atl', 'ĠT', 'la', 'ix', 'p', 'ou', 'alk', 'a', 'Ġkal', 'akil', 'ist', 'li', 'Ġ"', 'In', 'Ġtot', 'ots', 'int', 'li', 'Ġit', 'oka', 'Ġto', "'"] ...`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

**DeepSeek-V4-Flash** — 45 tokens, round-trip ✅
- ids: `[21, 894, 1431, 75, 259, 4558, 1423, 4269, 282, 435, 2198, 660, 99481, 6457, 549, 276, 295, 99481, 30805, 78, 330, 4558, 1423, 82, 293, 2117, 67, 25704, 480, 321, 435, 2198, 582, 1124, 2889, 3153, 650, 2198, 436, 24835] ...`
- tokens: `['3', 'ĠY', 'ey', 'i', 'Ġt', 'la', 'ix', 'po', 'al', 'ist', 'li', 'ĠIn', 'Ġtl', 'ali', 'Ġu', 'an', 'Ġin', 'Ġtl', 'akat', 'l', 'ĠT', 'la', 'ix', 'p', 'ou', 'alk', 'a', 'Ġkal', 'ak', 'il', 'ist', 'li', 'Ġ"', 'In', 'Ġtot', 'ots', 'int', 'li', 'Ġit', 'oka'] ...`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

**GLM-5.2** — 44 tokens, round-trip ✅
- ids: `[18, 809, 1195, 72, 259, 4260, 941, 5368, 52720, 742, 758, 29681, 7955, 575, 276, 304, 29681, 585, 58924, 350, 4260, 941, 79, 283, 1692, 64, 35179, 585, 321, 380, 742, 330, 641, 2401, 2412, 396, 742, 432, 30645, 311] ...`
- tokens: `['3', 'ĠY', 'ey', 'i', 'Ġt', 'la', 'ix', 'po', 'alist', 'li', 'ĠIn', 'Ġtl', 'ali', 'Ġu', 'an', 'Ġin', 'Ġtl', 'ak', 'atl', 'ĠT', 'la', 'ix', 'p', 'ou', 'alk', 'a', 'Ġkal', 'ak', 'il', 'ist', 'li', 'Ġ"', 'In', 'Ġtot', 'ots', 'int', 'li', 'Ġit', 'oka', 'Ġto'] ...`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[18, 1141, 2025, 72, 258, 7288, 1274, 7138, 120523, 2504, 994, 54080, 10967, 389, 279, 306, 54080, 73721, 75, 377, 7288, 1274, 79, 280, 2503, 64, 36757, 732, 121808, 2504, 414, 767, 4215, 3986, 590, 2504, 483, 43706, 308, 6] ...`
- tokens: `['3', 'ĠY', 'ey', 'i', 'Ġt', 'la', 'ix', 'po', 'alist', 'li', 'ĠIn', 'Ġtl', 'ali', 'Ġu', 'an', 'Ġin', 'Ġtl', 'akat', 'l', 'ĠT', 'la', 'ix', 'p', 'ou', 'alk', 'a', 'Ġkal', 'ak', 'ilist', 'li', 'Ġ"', 'In', 'Ġtot', 'ots', 'int', 'li', 'Ġit', 'oka', 'Ġto', "'"] ...`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

**NLLB-200** — 36 tokens, round-trip ❌
- ids: `[315, 1204, 486, 2641, 2538, 449, 107090, 25, 717, 2641, 25, 78, 4, 108, 7, 40340, 248069, 155208, 2538, 75898, 42798, 129280, 99311, 25, 69, 8601, 2349, 3798, 752, 25, 796, 926, 202, 248116, 252, 10183]`
- tokens: `['▁3', '▁Ye', 'yi', '▁tla', 'ix', 'po', 'alist', 'li', '▁In', '▁tla', 'li', '▁u', 'an', '▁in', '▁t', 'lakat', 'l', '▁Tla', 'ix', 'pou', 'alka', '▁kalak', 'ilist', 'li', '▁"', 'In', '▁tot', 'ots', 'int', 'li', '▁it', 'oka', '▁to', "'", 'yo', '"...']`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[54, 35, 92, 104, 124, 108, 35, 119, 111, 100, 108, 123, 115, 114, 100, 111, 108, 118, 119, 111, 108, 35, 76, 113, 35, 119, 111, 100, 111, 108, 35, 120, 100, 113, 35, 108, 113, 35, 119, 111] ...`
- tokens: `['3', ' ', 'Y', 'e', 'y', 'i', ' ', 't', 'l', 'a', 'i', 'x', 'p', 'o', 'a', 'l', 'i', 's', 't', 'l', 'i', ' ', 'I', 'n', ' ', 't', 'l', 'a', 'l', 'i', ' ', 'u', 'a', 'n', ' ', 'i', 'n', ' ', 't', 'l'] ...`
- decoded: `3 Yeyi tlaixpoalistli In tlali uan in tlakatl Tlaixpoualka kalakilistli "In tototsintli itoka to'yo"…`

---
### ncx — Nahuatl, Central Puebla

**Source text (first 100 chars):**
> Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…

**Tachiwin (ours)** — 36 tokens, round-trip ✅
- ids: `[8009, 356, 6255, 630, 2609, 688, 553, 1121, 12793, 10814, 322, 1700, 8960, 908, 917, 1894, 777, 566, 566, 707, 1236, 45677, 1210, 370, 910, 22043, 4758, 49293, 8011, 746, 4877, 13110, 1670, 1292, 369, 1506]`
- tokens: `['Mex', 'k', 'oĠM', 'as', 'eu', 'alĠ', 'al', 'te', 'Pe', 'MeĠ', 'I', 'paĠ', 'ininĠ', 'xi', 'uj', 'ten', ',Ġn', 'on', 'on', 'ku', 'aĠma', 'seual', 'meĠ', 'y', 'eâĢĻ', 'uanĠk', 'achiĠ', 'chikau', 'akĠk', 'aâĢĻ', 'kal', 'aâĢĻt', 'enĠt', 'lenĠ', 'x', 'âĢ¦']`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…`

**GPT-2** — 48 tokens, round-trip ✅
- ids: `[24670, 7204, 337, 589, 723, 435, 660, 6435, 5308, 314, 8957, 287, 259, 2124, 16115, 73, 1452, 11, 1729, 261, 74, 6413, 285, 589, 723, 1326, 9838, 447, 247, 7258, 479, 14299, 442, 1134, 559, 461, 38387, 447, 247, 74] ...`
- tokens: `['Mex', 'ko', 'ĠM', 'ase', 'ual', 'Ġal', 'te', 'Pe', 'Me', 'ĠI', 'pa', 'Ġin', 'in', 'Ġx', 'iu', 'j', 'ten', ',', 'Ġnon', 'on', 'k', 'ua', 'Ġm', 'ase', 'ual', 'me', 'Ġye', 'âĢ', 'Ļ', 'uan', 'Ġk', 'achi', 'Ġch', 'ik', 'au', 'ak', 'Ġka', 'âĢ', 'Ļ', 'k'] ...`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 43 tokens, round-trip ✅
- ids: `[52665, 9509, 386, 521, 940, 45008, 10407, 7979, 358, 6733, 304, 258, 38690, 9832, 2002, 11, 2536, 263, 74, 4381, 296, 521, 940, 2727, 20043, 529, 10602, 597, 31464, 523, 1609, 2933, 587, 16909, 529, 74, 6181, 1431, 268, 259] ...`
- tokens: `['Mex', 'ko', ' M', 'ase', 'ual', ' alte', 'Pe', 'Me', ' I', 'pa', ' in', 'in', ' xi', 'uj', 'ten', ',', ' non', 'on', 'k', 'ua', ' m', 'ase', 'ual', 'me', ' ye', '’', 'uan', ' k', 'achi', ' ch', 'ik', 'au', 'ak', ' ka', '’', 'k', 'ala', '’t', 'en', ' t'] ...`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…`

**GPT-4o / GPT-5.x (o200k_base)** — 40 tokens, round-trip ✅
- ids: `[90647, 3593, 391, 618, 850, 51195, 10950, 5507, 357, 3899, 306, 258, 26869, 5848, 1305, 11, 2893, 40866, 2425, 112979, 850, 1047, 9225, 438, 9478, 372, 39424, 104014, 753, 422, 1908, 438, 74, 2528, 438, 1305, 260, 3303, 1215, 1131]`
- tokens: `['Mex', 'ko', ' M', 'ase', 'ual', ' alte', 'Pe', 'Me', ' I', 'pa', ' in', 'in', ' xi', 'uj', 'ten', ',', ' non', 'onk', 'ua', ' mase', 'ual', 'me', ' ye', '’', 'uan', ' k', 'achi', ' chik', 'au', 'ak', ' ka', '’', 'k', 'ala', '’', 'ten', ' t', 'len', ' x', '…']`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[55461, 3799, 587, 781, 884, 53372, 10423, 5191, 564, 4423, 528, 495, 40702, 3751, 1571, 236764, 1908, 99228, 3271, 520, 781, 884, 1336, 12444, 236858, 5751, 620, 24914, 189348, 826, 628, 5361, 236858, 156026, 236858, 1571, 494, 3469, 1123, 237064]`
- tokens: `['Mex', 'ko', '▁M', 'ase', 'ual', '▁alte', 'Pe', 'Me', '▁I', 'pa', '▁in', 'in', '▁xi', 'uj', 'ten', ',', '▁non', 'onk', 'ua', '▁m', 'ase', 'ual', 'me', '▁ye', '’', 'uan', '▁k', 'achi', '▁chik', 'au', 'ak', '▁ka', '’', 'kala', '’', 'ten', '▁t', 'len', '▁x', '…']`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…`

**Meta Muse Glimmer** — 41 tokens, round-trip ✅
- ids: `[155187, 3389, 376, 635, 833, 34733, 14007, 7249, 372, 4467, 310, 259, 39010, 2987, 1272, 24, 1996, 42417, 2563, 287, 635, 833, 1099, 17842, 524, 5349, 383, 45476, 522, 558, 1072, 447, 5233, 524, 177385, 524, 1272, 260, 3370, 831] ...`
- tokens: `['Mex', 'ko', 'ĠM', 'ase', 'ual', 'Ġalte', 'Pe', 'Me', 'ĠI', 'pa', 'Ġin', 'in', 'Ġxi', 'uj', 'ten', ',', 'Ġnon', 'onk', 'ua', 'Ġm', 'ase', 'ual', 'me', 'Ġye', 'âĢĻ', 'uan', 'Ġk', 'achi', 'Ġch', 'ik', 'au', 'ak', 'Ġka', 'âĢĻ', 'kala', 'âĢĻ', 'ten', 'Ġt', 'len', 'Ġx'] ...`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…`

**Mistral Large 3** — 34 tokens, round-trip ❌
- ids: `[76911, 3505, 1077, 1661, 1830, 60072, 17851, 9180, 46895, 1493, 36427, 5570, 1106, 1991, 1044, 15095, 1263, 4106, 1325, 1661, 1830, 58629, 1117, 2395, 1664, 1521, 1552, 1786, 59567, 1489, 91449, 1297, 5197, 1120]`
- tokens: `['Mex', 'ko', 'M', 'ase', 'ual', 'alte', 'Pe', 'Me', 'Ip', 'ain', 'inx', 'iu', 'j', 'ten', ',', 'non', 'on', 'ku', 'am', 'ase', 'ual', 'meye', 'u', 'ank', 'ach', 'ich', 'ik', 'au', 'akk', 'ak', 'alat', 'ent', 'len', 'x']`
- decoded: `MexkoMaseualaltePeMeIpaininxiujten,nononkuamaseualmeyeuankachichikauakkakalatentlenx`

**Qwen3.8** — 42 tokens, round-trip ✅
- ids: `[49828, 9048, 380, 507, 899, 42456, 9894, 7575, 353, 6387, 303, 258, 36346, 9348, 1893, 11, 2397, 263, 74, 4144, 295, 507, 899, 2573, 18886, 515, 10077, 580, 29375, 509, 1524, 2770, 570, 16017, 515, 213390, 1357, 268, 259, 2798] ...`
- tokens: `['Mex', 'ko', 'ĠM', 'ase', 'ual', 'Ġalte', 'Pe', 'Me', 'ĠI', 'pa', 'Ġin', 'in', 'Ġxi', 'uj', 'ten', ',', 'Ġnon', 'on', 'k', 'ua', 'Ġm', 'ase', 'ual', 'me', 'Ġye', 'âĢĻ', 'uan', 'Ġk', 'achi', 'Ġch', 'ik', 'au', 'ak', 'Ġka', 'âĢĻ', 'kala', 'âĢĻt', 'en', 'Ġt', 'len'] ...`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…`

**DeepSeek-V4-Flash** — 42 tokens, round-trip ✅
- ids: `[60797, 5483, 373, 726, 814, 99509, 13902, 9130, 342, 6256, 295, 261, 44357, 4421, 1424, 14, 2408, 91168, 5207, 292, 726, 814, 2083, 13965, 442, 7243, 473, 38689, 537, 635, 1751, 480, 9806, 442, 77, 6411, 442, 1424, 259, 6321] ...`
- tokens: `['Mex', 'ko', 'ĠM', 'ase', 'ual', 'Ġalte', 'Pe', 'Me', 'ĠI', 'pa', 'Ġin', 'in', 'Ġxi', 'uj', 'ten', ',', 'Ġnon', 'onk', 'ua', 'Ġm', 'ase', 'ual', 'me', 'Ġye', 'âĢĻ', 'uan', 'Ġk', 'achi', 'Ġch', 'ik', 'au', 'ak', 'Ġka', 'âĢĻ', 'k', 'ala', 'âĢĻ', 'ten', 'Ġt', 'len'] ...`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…`

**GLM-5.2** — 43 tokens, round-trip ✅
- ids: `[51226, 9322, 386, 519, 928, 43657, 10192, 7823, 358, 6595, 304, 258, 37395, 9631, 1960, 11, 2477, 263, 74, 4284, 296, 519, 928, 2660, 19441, 527, 10381, 595, 30247, 521, 1579, 2863, 585, 16487, 527, 74, 6053, 1405, 268, 259] ...`
- tokens: `['Mex', 'ko', 'ĠM', 'ase', 'ual', 'Ġalte', 'Pe', 'Me', 'ĠI', 'pa', 'Ġin', 'in', 'Ġxi', 'uj', 'ten', ',', 'Ġnon', 'on', 'k', 'ua', 'Ġm', 'ase', 'ual', 'me', 'Ġye', 'âĢĻ', 'uan', 'Ġk', 'achi', 'Ġch', 'ik', 'au', 'ak', 'Ġka', 'âĢĻ', 'k', 'ala', 'âĢĻt', 'en', 'Ġt'] ...`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[100891, 13085, 456, 689, 1347, 499, 1027, 11804, 8452, 374, 10679, 306, 259, 51021, 13453, 2437, 11, 3669, 123595, 6972, 300, 689, 1347, 3185, 22400, 553, 14393, 718, 43654, 650, 2046, 1187, 732, 12859, 553, 74, 8128, 1639, 271, 258] ...`
- tokens: `['Mex', 'ko', 'ĠM', 'ase', 'ual', 'Ġal', 'te', 'Pe', 'Me', 'ĠI', 'pa', 'Ġin', 'in', 'Ġxi', 'uj', 'ten', ',', 'Ġnon', 'onk', 'ua', 'Ġm', 'ase', 'ual', 'me', 'Ġye', 'âĢĻ', 'uan', 'Ġk', 'achi', 'Ġch', 'ik', 'au', 'ak', 'Ġka', 'âĢĻ', 'k', 'ala', 'âĢĻt', 'en', 'Ġt'] ...`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…`

**NLLB-200** — 34 tokens, round-trip ❌
- ids: `[22495, 353, 148245, 173198, 64313, 47898, 16136, 197878, 108, 12, 3512, 2343, 698, 248079, 149945, 31991, 756, 27503, 72931, 367, 3, 5735, 88545, 49775, 188161, 99, 3, 8865, 3, 698, 2271, 11, 397, 284]`
- tokens: `['▁Mex', 'ko', '▁Mase', 'ual', '▁alte', 'Pe', 'Me', '▁Ipa', '▁in', 'in', '▁xi', 'uj', 'ten', ',', '▁nonon', 'kua', '▁mas', 'eu', 'alme', '▁ye', '<unk>', 'uan', '▁kachi', '▁chika', 'uak', '▁ka', '<unk>', 'kala', '<unk>', 'ten', '▁tl', 'en', '▁x', '...']`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye<unk>uan kachi chikauak ka<unk>kala<un…`

**ByT5 (pure byte-level)** — 109 tokens, round-trip ✅
- ids: `[80, 104, 123, 110, 114, 35, 80, 100, 118, 104, 120, 100, 111, 35, 100, 111, 119, 104, 83, 104, 80, 104, 35, 76, 115, 100, 35, 108, 113, 108, 113, 35, 123, 108, 120, 109, 119, 104, 113, 47] ...`
- tokens: `['M', 'e', 'x', 'k', 'o', ' ', 'M', 'a', 's', 'e', 'u', 'a', 'l', ' ', 'a', 'l', 't', 'e', 'P', 'e', 'M', 'e', ' ', 'I', 'p', 'a', ' ', 'i', 'n', 'i', 'n', ' ', 'x', 'i', 'u', 'j', 't', 'e', 'n', ','] ...`
- decoded: `Mexko Maseual altePeMe Ipa inin xiujten, nononkua maseualme ye’uan kachi chikauak ka’kala’ten tlen x…`

---
### azn — Meshikan de San Agustin Buenaventura y de Santa Cruz

**Source text (first 100 chars):**
> Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…

**Tachiwin (ours)** — 35 tokens, round-trip ✅
- ids: `[317, 1342, 649, 549, 610, 5541, 830, 687, 780, 674, 851, 1964, 636, 731, 15890, 553, 712, 3157, 6098, 580, 756, 6680, 31309, 5428, 598, 650, 3157, 3780, 688, 1749, 8988, 31940, 650, 624, 1506]`
- tokens: `['D', 'elĠm', 'ot', 'an', 'esĠ', 'delĠm', 'ow', 'ic', 'ati', 'ax', 'Ġca', 'del', 'Ġy', 'ok', 'Ġmot', 'al', 'ex', 'Ġmo', 'chip', 'ti', 'aĠp', 'aĠinĠ', 'tacu', 'icu', 'il', 'ol', 'Ġmo', 'chiw', 'alĠ', 'caj', 'aĠtat', 'ekipan', 'ol', 'Ġp', 'âĢ¦']`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

**GPT-2** — 42 tokens, round-trip ✅
- ids: `[13856, 2369, 7305, 1619, 285, 322, 291, 265, 544, 87, 269, 6959, 331, 482, 2369, 1000, 87, 285, 5374, 10257, 544, 14187, 287, 26142, 84, 291, 84, 346, 349, 285, 5374, 14246, 282, 269, 27792, 256, 378, 74, 541, 22012] ...`
- tokens: `['Del', 'Ġmot', 'anes', 'Ġdel', 'Ġm', 'ow', 'ic', 'at', 'ia', 'x', 'Ġc', 'adel', 'Ġy', 'ok', 'Ġmot', 'ale', 'x', 'Ġm', 'och', 'ipt', 'ia', 'Ġpa', 'Ġin', 'Ġtac', 'u', 'ic', 'u', 'il', 'ol', 'Ġm', 'och', 'iw', 'al', 'Ġc', 'aja', 'Ġt', 'ate', 'k', 'ip', 'anol'] ...`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 37 tokens, round-trip ✅
- ids: `[16939, 3937, 14997, 1624, 296, 363, 292, 266, 689, 87, 272, 15503, 90777, 3937, 56975, 4647, 331, 11696, 689, 7251, 304, 60388, 84, 292, 58797, 337, 4647, 14946, 27495, 272, 19580, 259, 349, 13694, 39710, 281, 1981]`
- tokens: `['Del', ' mot', 'anes', ' del', ' m', 'ow', 'ic', 'at', 'ia', 'x', ' c', 'adel', ' yok', ' mot', 'alex', ' mo', 'ch', 'ipt', 'ia', ' pa', ' in', ' tac', 'u', 'ic', 'uil', 'ol', ' mo', 'chi', 'wal', ' c', 'aja', ' t', 'ate', 'kip', 'anol', ' p', '…']`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

**GPT-4o / GPT-5.x (o200k_base)** — 34 tokens, round-trip ✅
- ids: `[8404, 3598, 28047, 1083, 180313, 291, 37241, 87, 14779, 296, 20925, 284, 3556, 490, 123681, 12656, 535, 2428, 306, 260, 43575, 291, 2726, 340, 2093, 12172, 22314, 72706, 260, 379, 27327, 64398, 275, 1131]`
- tokens: `['Del', ' mot', 'anes', ' del', ' mow', 'ic', 'atia', 'x', ' cad', 'el', ' yok', ' m', 'otal', 'ex', ' moch', 'ipt', 'ia', ' pa', ' in', ' t', 'acu', 'ic', 'uil', 'ol', ' mo', 'chi', 'wal', ' caja', ' t', 'ate', 'kip', 'anol', ' p', '…']`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

**Gemma 4** — 34 tokens, round-trip ✅
- ids: `[12846, 2417, 9305, 1162, 212639, 525, 31220, 236781, 13843, 535, 41231, 2417, 86733, 3152, 6411, 693, 722, 3306, 528, 60393, 236756, 39072, 543, 551, 3152, 6411, 16396, 74480, 494, 93131, 760, 22355, 510, 237064]`
- tokens: `['Del', '▁mot', 'anes', '▁del', '▁mow', 'ic', 'atia', 'x', '▁cad', 'el', '▁yok', '▁mot', 'alex', '▁mo', 'chi', 'pt', 'ia', '▁pa', '▁in', '▁tac', 'u', 'icu', 'il', 'ol', '▁mo', 'chi', 'wal', '▁caja', '▁t', 'atek', 'ip', 'anol', '▁p', '…']`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

**Meta Muse Glimmer** — 35 tokens, round-trip ✅
- ids: `[8101, 3202, 20963, 930, 287, 374, 291, 41528, 100, 14670, 301, 39341, 3202, 120315, 2607, 9342, 475, 501, 3091, 310, 260, 44959, 47999, 320, 337, 2607, 9342, 18404, 90653, 260, 379, 31271, 34112, 276, 1456]`
- tokens: `['Del', 'Ġmot', 'anes', 'Ġdel', 'Ġm', 'ow', 'ic', 'atia', 'x', 'Ġcad', 'el', 'Ġyok', 'Ġmot', 'alex', 'Ġmo', 'chi', 'pt', 'ia', 'Ġpa', 'Ġin', 'Ġt', 'acu', 'icu', 'il', 'ol', 'Ġmo', 'chi', 'wal', 'Ġcaja', 'Ġt', 'ate', 'kip', 'anol', 'Ġp', 'âĢ¦']`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

**Mistral Large 3** — 34 tokens, round-trip ❌
- ids: `[19202, 48690, 24959, 12309, 1109, 1392, 1290, 36655, 41501, 1332, 1944, 1662, 1109, 5310, 1948, 1109, 4561, 19470, 45969, 4311, 25058, 1290, 47881, 1336, 1109, 4561, 1105, 21836, 1099, 93056, 1419, 53865, 22706, 1112]`
- tokens: `['Del', 'mot', 'anes', 'del', 'm', 'ow', 'ic', 'atia', 'xc', 'ad', 'ely', 'ok', 'm', 'otal', 'ex', 'm', 'och', 'ipt', 'iap', 'aint', 'acu', 'ic', 'uil', 'ol', 'm', 'och', 'i', 'wal', 'c', 'ajat', 'ate', 'kip', 'anol', 'p']`
- decoded: `Delmotanesdelmowicatiaxcadelyokmotalexmochiptiapaintacuicuilolmochiwalcajatatekipanolp`

**Qwen3.8** — 34 tokens, round-trip ✅
- ids: `[16044, 3724, 14234, 1538, 295, 358, 291, 177955, 87, 272, 14709, 86594, 3724, 54001, 228012, 11113, 667, 6885, 303, 57284, 84, 291, 55763, 335, 4396, 14183, 25553, 186421, 259, 344, 13002, 37328, 280, 1873]`
- tokens: `['Del', 'Ġmot', 'anes', 'Ġdel', 'Ġm', 'ow', 'ic', 'atia', 'x', 'Ġc', 'adel', 'Ġyok', 'Ġmot', 'alex', 'Ġmoch', 'ipt', 'ia', 'Ġpa', 'Ġin', 'Ġtac', 'u', 'ic', 'uil', 'ol', 'Ġmo', 'chi', 'wal', 'Ġcaja', 'Ġt', 'ate', 'kip', 'anol', 'Ġp', 'âĢ¦']`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

**DeepSeek-V4-Flash** — 38 tokens, round-trip ✅
- ids: `[23768, 3358, 19167, 1543, 292, 359, 297, 268, 99880, 274, 17827, 383, 633, 3358, 282, 1289, 4698, 11540, 529, 601, 2864, 295, 259, 30244, 297, 56629, 331, 4698, 11540, 22711, 274, 17172, 259, 434, 10691, 18936, 280, 1248]`
- tokens: `['Del', 'Ġmot', 'anes', 'Ġdel', 'Ġm', 'ow', 'ic', 'at', 'iax', 'Ġc', 'adel', 'Ġy', 'ok', 'Ġmot', 'al', 'ex', 'Ġmo', 'chi', 'pt', 'ia', 'Ġpa', 'Ġin', 'Ġt', 'acu', 'ic', 'uil', 'ol', 'Ġmo', 'chi', 'wal', 'Ġc', 'aja', 'Ġt', 'ate', 'kip', 'anol', 'Ġp', 'âĢ¦']`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

**GLM-5.2** — 36 tokens, round-trip ✅
- ids: `[16516, 3852, 14645, 1594, 296, 363, 292, 266, 685, 87, 272, 15139, 88935, 3852, 55499, 4544, 331, 11437, 685, 7106, 304, 58877, 84, 292, 57303, 337, 4544, 14594, 26312, 148841, 259, 349, 13380, 38402, 281, 1940]`
- tokens: `['Del', 'Ġmot', 'anes', 'Ġdel', 'Ġm', 'ow', 'ic', 'at', 'ia', 'x', 'Ġc', 'adel', 'Ġyok', 'Ġmot', 'alex', 'Ġmo', 'ch', 'ipt', 'ia', 'Ġpa', 'Ġin', 'Ġtac', 'u', 'ic', 'uil', 'ol', 'Ġmo', 'chi', 'wal', 'Ġcaja', 'Ġt', 'ate', 'kip', 'anol', 'Ġp', 'âĢ¦']`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

**Kimi K2.6** — 39 tokens, round-trip ✅
- ids: `[19810, 5622, 16280, 2441, 300, 394, 301, 266, 985, 87, 275, 24773, 364, 687, 5622, 73853, 300, 10216, 14510, 985, 13484, 306, 123565, 84, 53374, 334, 360, 300, 10216, 23814, 283, 275, 27290, 258, 410, 20476, 57172, 286, 4635]`
- tokens: `['Del', 'Ġmot', 'anes', 'Ġdel', 'Ġm', 'ow', 'ic', 'at', 'ia', 'x', 'Ġc', 'adel', 'Ġy', 'ok', 'Ġmot', 'alex', 'Ġm', 'och', 'ipt', 'ia', 'Ġpa', 'Ġin', 'Ġtac', 'u', 'icu', 'il', 'ol', 'Ġm', 'och', 'iw', 'al', 'Ġc', 'aja', 'Ġt', 'ate', 'kip', 'anol', 'Ġp', 'âĢ¦']`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

**NLLB-200** — 34 tokens, round-trip ❌
- ids: `[20998, 1854, 106936, 597, 316, 347, 6010, 97, 248153, 13557, 60, 6256, 76506, 20228, 316, 41513, 7286, 308, 108, 133, 1107, 17463, 73, 93, 316, 981, 5187, 224882, 2832, 77, 226895, 93, 17, 284]`
- tokens: `['▁Del', '▁mot', 'anes', '▁del', '▁mo', 'wi', 'cat', 'ia', 'x', '▁cad', 'el', '▁yok', '▁mota', 'lex', '▁mo', 'chip', 'tia', '▁pa', '▁in', '▁ta', 'cu', 'icu', 'il', 'ol', '▁mo', 'chi', 'wal', '▁caja', '▁tat', 'ek', 'ipan', 'ol', '▁p', '...']`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[71, 104, 111, 35, 112, 114, 119, 100, 113, 104, 118, 35, 103, 104, 111, 35, 112, 114, 122, 108, 102, 100, 119, 108, 100, 123, 35, 102, 100, 103, 104, 111, 35, 124, 114, 110, 35, 112, 114, 119] ...`
- tokens: `['D', 'e', 'l', ' ', 'm', 'o', 't', 'a', 'n', 'e', 's', ' ', 'd', 'e', 'l', ' ', 'm', 'o', 'w', 'i', 'c', 'a', 't', 'i', 'a', 'x', ' ', 'c', 'a', 'd', 'e', 'l', ' ', 'y', 'o', 'k', ' ', 'm', 'o', 't'] ...`
- decoded: `Del motanes del mowicatiax cadel yok motalex mochiptia pa in tacuicuilol mochiwal caja tatekipanol p…`

---
### ngu — Nauatlajtojli

**Source text (first 100 chars):**
> TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…

**Tachiwin (ours)** — 34 tokens, round-trip ✅
- ids: `[333, 4167, 6601, 4167, 17130, 336, 1554, 333, 1517, 502, 36324, 912, 830, 28570, 978, 2556, 63099, 29192, 4048, 649, 1362, 707, 1423, 57134, 31873, 23986, 1048, 14608, 1402, 28277, 6057, 1012, 9116, 1506]`
- tokens: `['T', 'LA', 'HT', 'LA', 'PO', 'W', 'AL', 'T', 'IN', 'Ġ', 'omot', 'lak', 'ow', 'iht', 'oy', 'aĠi', 'ikni', '.ĠNimanĠ', 'ipanĠ', 'ot', 'zi', 'ku', 'ink', 'iĠwanĠ', 'okiw', 'ilank', 'i,Ġ', 'ayak', 'moĠ', 'okik', 'awil', 'iĠm', 'aĠkit', 'âĢ¦']`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

**GPT-2** — 47 tokens, round-trip ✅
- ids: `[51, 13534, 6535, 43, 2969, 3913, 31429, 1268, 267, 27926, 75, 461, 322, 72, 4352, 23790, 1312, 1134, 8461, 13, 399, 24086, 20966, 272, 267, 22877, 28643, 38799, 266, 272, 267, 4106, 86, 346, 962, 72, 11, 38762, 461, 5908] ...`
- tokens: `['T', 'LA', 'HT', 'L', 'AP', 'OW', 'ALT', 'IN', 'Ġo', 'mot', 'l', 'ak', 'ow', 'i', 'ht', 'oya', 'Ġi', 'ik', 'ni', '.', 'ĠN', 'iman', 'Ġip', 'an', 'Ġo', 'tz', 'iku', 'inki', 'Ġw', 'an', 'Ġo', 'ki', 'w', 'il', 'ank', 'i', ',', 'Ġay', 'ak', 'mo'] ...`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 44 tokens, round-trip ✅
- ids: `[13778, 32, 2607, 18326, 2089, 54, 36930, 691, 8019, 354, 75, 587, 72438, 427, 47162, 602, 1609, 7907, 13, 452, 40310, 6125, 276, 14479, 89, 39342, 50509, 78853, 5509, 38181, 321, 1201, 72, 11, 19432, 587, 6489, 5509, 1609, 675] ...`
- tokens: `['TL', 'A', 'HT', 'LA', 'PO', 'W', 'ALT', 'IN', ' om', 'ot', 'l', 'ak', 'owi', 'ht', 'oya', ' i', 'ik', 'ni', '.', ' N', 'iman', ' ip', 'an', ' ot', 'z', 'iku', 'inki', ' wan', ' ok', 'iw', 'il', 'ank', 'i', ',', ' ay', 'ak', 'mo', ' ok', 'ik', 'aw'] ...`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

**GPT-4o / GPT-5.x (o200k_base)** — 42 tokens, round-trip ✅
- ids: `[51, 11991, 4145, 43, 2685, 5593, 68414, 965, 2030, 346, 42836, 59216, 470, 26755, 575, 507, 1906, 13, 478, 30576, 7993, 270, 5806, 89, 11169, 56341, 20799, 293, 3129, 76077, 75435, 11, 4199, 422, 3690, 4763, 507, 1134, 2751, 831] ...`
- tokens: `['T', 'LA', 'HT', 'L', 'AP', 'OW', 'ALT', 'IN', ' om', 'ot', 'lak', 'owi', 'ht', 'oya', ' i', 'ik', 'ni', '.', ' N', 'iman', ' ip', 'an', ' ot', 'z', 'iku', 'inki', ' wan', ' o', 'ki', 'wil', 'anki', ',', ' ay', 'ak', 'mo', ' ok', 'ik', 'aw', 'ili', ' ma'] ...`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[236774, 11319, 4080, 138268, 5130, 49531, 1204, 5190, 557, 28950, 36581, 613, 30548, 858, 727, 3598, 236761, 646, 28417, 11991, 508, 5682, 236802, 20517, 55097, 34713, 512, 3514, 53998, 93758, 236764, 167563, 1289, 7546, 727, 1348, 2520, 3504, 5689, 237064]`
- tokens: `['T', 'LA', 'HT', 'LAP', 'OW', 'ALT', 'IN', '▁om', 'ot', 'lak', 'owi', 'ht', 'oya', '▁i', 'ik', 'ni', '.', '▁N', 'iman', '▁ip', 'an', '▁ot', 'z', 'iku', 'inki', '▁wan', '▁o', 'ki', 'wil', 'anki', ',', '▁ayak', 'mo', '▁ok', 'ik', 'aw', 'ili', '▁ma', '▁kit', '…']`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[64, 15208, 4545, 167475, 6213, 65485, 952, 3390, 359, 30041, 18934, 467, 42301, 597, 558, 1690, 26, 448, 33476, 14214, 270, 4995, 102, 17001, 64715, 50943, 289, 2625, 60708, 80495, 24, 198336, 3615, 6286, 558, 1269, 3770, 2228, 14198, 1456]`
- tokens: `['T', 'LA', 'HT', 'LAP', 'OW', 'ALT', 'IN', 'Ġom', 'ot', 'lak', 'owi', 'ht', 'oya', 'Ġi', 'ik', 'ni', '.', 'ĠN', 'iman', 'Ġip', 'an', 'Ġot', 'z', 'iku', 'inki', 'Ġwan', 'Ġo', 'ki', 'wil', 'anki', ',', 'Ġayak', 'mo', 'Ġok', 'ik', 'aw', 'ili', 'Ġma', 'Ġkit', 'âĢ¦']`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

**Mistral Large 3** — 39 tokens, round-trip ❌
- ids: `[1084, 10265, 8395, 1076, 6292, 12381, 113517, 3174, 19026, 50878, 27235, 1478, 2340, 2464, 1552, 2729, 8787, 40163, 1586, 1271, 1360, 1122, 15636, 38465, 12407, 23572, 89203, 2395, 1105, 1044, 1417, 1489, 1109, 4046, 1552, 3026, 1318, 1329, 115606]`
- tokens: `['T', 'LA', 'HT', 'L', 'AP', 'OW', 'ALT', 'IN', 'omot', 'lak', 'owi', 'ht', 'oy', 'ai', 'ik', 'ni', '.N', 'iman', 'ip', 'an', 'ot', 'z', 'iku', 'inki', 'wan', 'oki', 'wil', 'ank', 'i', ',', 'ay', 'ak', 'm', 'ook', 'ik', 'aw', 'il', 'im', 'akit']`
- decoded: `TLAHTLAPOWALTINomotlakowihtoyaiikni.Nimanipanotzikuinkiwanokiwilanki,ayakmookikawilimakit`

**Qwen3.8** — 42 tokens, round-trip ✅
- ids: `[13082, 32, 2464, 17311, 1977, 54, 34643, 669, 7613, 349, 160188, 68917, 418, 44525, 585, 1524, 7505, 13, 443, 37912, 5808, 276, 13742, 89, 36974, 47747, 75095, 5226, 35851, 319, 1140, 72, 11, 216711, 6154, 5226, 1524, 654, 3789, 7256] ...`
- tokens: `['TL', 'A', 'HT', 'LA', 'PO', 'W', 'ALT', 'IN', 'Ġom', 'ot', 'lak', 'owi', 'ht', 'oya', 'Ġi', 'ik', 'ni', '.', 'ĠN', 'iman', 'Ġip', 'an', 'Ġot', 'z', 'iku', 'inki', 'Ġwan', 'Ġok', 'iw', 'il', 'ank', 'i', ',', 'Ġayak', 'mo', 'Ġok', 'ik', 'aw', 'ili', 'Ġma'] ...`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

**DeepSeek-V4-Flash** — 42 tokens, round-trip ✅
- ids: `[54, 11318, 10311, 46, 3973, 8309, 59410, 1922, 6320, 347, 32710, 42886, 491, 42141, 1008, 635, 5787, 16, 471, 37816, 25341, 276, 11078, 92, 16251, 48603, 72779, 277, 4839, 80690, 110614, 14, 20233, 480, 7129, 9109, 635, 1649, 3421, 5164] ...`
- tokens: `['T', 'LA', 'HT', 'L', 'AP', 'OW', 'ALT', 'IN', 'Ġom', 'ot', 'lak', 'owi', 'ht', 'oya', 'Ġi', 'ik', 'ni', '.', 'ĠN', 'iman', 'Ġip', 'an', 'Ġot', 'z', 'iku', 'inki', 'Ġwan', 'Ġo', 'ki', 'wil', 'anki', ',', 'Ġay', 'ak', 'mo', 'Ġok', 'ik', 'aw', 'ili', 'Ġma'] ...`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

**GLM-5.2** — 43 tokens, round-trip ✅
- ids: `[13461, 32, 2545, 17819, 2045, 54, 35651, 687, 7861, 354, 135110, 70796, 426, 45784, 600, 1579, 7751, 13, 451, 38998, 5997, 276, 14138, 89, 38038, 49092, 77130, 5394, 36887, 321, 1180, 72, 11, 18864, 585, 6355, 5394, 1579, 672, 3921] ...`
- tokens: `['TL', 'A', 'HT', 'LA', 'PO', 'W', 'ALT', 'IN', 'Ġom', 'ot', 'lak', 'owi', 'ht', 'oya', 'Ġi', 'ik', 'ni', '.', 'ĠN', 'iman', 'Ġip', 'an', 'Ġot', 'z', 'iku', 'inki', 'Ġwan', 'Ġok', 'iw', 'il', 'ank', 'i', ',', 'Ġay', 'ak', 'mo', 'Ġok', 'ik', 'aw', 'ili'] ...`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[12946, 32, 4820, 162312, 5256, 71419, 890, 20424, 114071, 732, 394, 72, 495, 63718, 1032, 2046, 8746, 13, 575, 58748, 10281, 279, 298, 19186, 39677, 81830, 91831, 8961, 23814, 334, 1730, 72, 11, 38524, 732, 13682, 8961, 2046, 1039, 5585] ...`
- tokens: `['TL', 'A', 'HT', 'LAP', 'OW', 'ALT', 'IN', 'Ġom', 'otl', 'ak', 'ow', 'i', 'ht', 'oya', 'Ġi', 'ik', 'ni', '.', 'ĠN', 'iman', 'Ġip', 'an', 'Ġo', 'tz', 'iku', 'inki', 'Ġwan', 'Ġok', 'iw', 'il', 'ank', 'i', ',', 'Ġay', 'ak', 'mo', 'Ġok', 'ik', 'aw', 'ili'] ...`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

**NLLB-200** — 39 tokens, round-trip ❌
- ids: `[109, 69279, 248102, 12355, 49889, 248254, 7830, 248102, 44, 543, 124, 14080, 13465, 208, 115, 211985, 240, 248075, 84, 8616, 30, 809, 2036, 242936, 56864, 1749, 127822, 248083, 7110, 307, 248079, 104351, 719, 911, 319, 16048, 112, 3958, 284]`
- tokens: `['▁T', 'LAH', 'T', 'LA', 'PO', 'W', 'AL', 'T', 'IN', '▁om', 'ot', 'lako', 'wih', 'to', 'ya', '▁iik', 'ni', '.', '▁N', 'iman', '▁i', 'pan', '▁ot', 'ziku', 'inki', '▁wan', '▁oki', 'w', 'ilan', 'ki', ',', '▁ayak', 'mo', '▁ok', 'ika', 'wili', '▁ma', '▁kit', '...']`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[87, 79, 68, 75, 87, 79, 68, 83, 82, 90, 68, 79, 87, 76, 81, 35, 114, 112, 114, 119, 111, 100, 110, 114, 122, 108, 107, 119, 114, 124, 100, 35, 108, 108, 110, 113, 108, 49, 35, 81] ...`
- tokens: `['T', 'L', 'A', 'H', 'T', 'L', 'A', 'P', 'O', 'W', 'A', 'L', 'T', 'I', 'N', ' ', 'o', 'm', 'o', 't', 'l', 'a', 'k', 'o', 'w', 'i', 'h', 't', 'o', 'y', 'a', ' ', 'i', 'i', 'k', 'n', 'i', '.', ' ', 'N'] ...`
- decoded: `TLAHTLAPOWALTIN omotlakowihtoya iikni. Niman ipan otzikuinki wan okiwilanki, ayakmo okikawili ma kit…`

---
### nhm — Ika mejikano, Ika nauatl

**Source text (first 100 chars):**
> Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …

**Tachiwin (ours)** — 27 tokens, round-trip ✅
- ids: `[60412, 6276, 33197, 1151, 6276, 1292, 329, 830, 6276, 1693, 44690, 6696, 34202, 14083, 1008, 34186, 1680, 325, 4837, 19423, 6849, 978, 1211, 587, 2296, 33386, 1506]`
- tokens: `['Wey', 'iĠT', 'lanawat', 'ill', 'iĠT', 'lenĠ', 'P', 'ow', 'iĠT', 'lal', 'nank', 'oton', 'alliĠ', 'Veracruz', 'ĠdeĠ', 'Ignaci', 'oĠdeĠlaĠ', 'L', 'lav', 'eĠte', 'ixk', 'oy', 'amp', 'anĠ', 'wanĠ', 'itechĠ', 'âĢ¦']`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

**GPT-2** — 40 tokens, round-trip ✅
- ids: `[1135, 48111, 309, 9620, 707, 265, 50173, 309, 11925, 14120, 72, 309, 75, 282, 77, 962, 18970, 36546, 4643, 330, 622, 89, 390, 16583, 48711, 390, 8591, 18315, 1015, 573, 844, 74, 726, 696, 272, 266, 272, 340, 3055, 3926]`
- tokens: `['We', 'yi', 'ĠT', 'lan', 'aw', 'at', 'illi', 'ĠT', 'len', 'ĠPow', 'i', 'ĠT', 'l', 'al', 'n', 'ank', 'oton', 'alli', 'ĠVer', 'ac', 'ru', 'z', 'Ġde', 'ĠIgn', 'acio', 'Ġde', 'Ġla', 'ĠLl', 'ave', 'Ġte', 'ix', 'k', 'oy', 'amp', 'an', 'Ġw', 'an', 'Ġit', 'ech', 'ĠâĢ¦']`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 40 tokens, round-trip ✅
- ids: `[54, 1216, 72, 350, 10946, 675, 266, 58268, 350, 2963, 24523, 72, 350, 75, 278, 77, 1201, 26934, 96893, 6383, 582, 63423, 409, 34881, 36970, 409, 1208, 445, 75, 525, 1028, 953, 74, 2303, 309, 857, 78853, 433, 4842, 4696]`
- tokens: `['W', 'ey', 'i', ' T', 'lan', 'aw', 'at', 'illi', ' T', 'len', ' Pow', 'i', ' T', 'l', 'al', 'n', 'ank', 'oton', 'alli', ' Ver', 'ac', 'ruz', ' de', ' Ign', 'acio', ' de', ' la', ' L', 'l', 'ave', ' te', 'ix', 'k', 'oy', 'am', 'pan', ' wan', ' it', 'ech', ' …']`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

**GPT-4o / GPT-5.x (o200k_base)** — 33 tokens, round-trip ✅
- ids: `[54, 33468, 353, 8068, 57598, 13515, 353, 3303, 33663, 72, 353, 46006, 77, 1104, 32749, 36888, 173163, 334, 169353, 334, 557, 71486, 577, 729, 1128, 74, 1107, 1515, 270, 20799, 480, 10171, 3762]`
- tokens: `['W', 'eyi', ' T', 'lan', 'awat', 'illi', ' T', 'len', ' Pow', 'i', ' T', 'lal', 'n', 'ank', 'oton', 'alli', ' Veracruz', ' de', ' Ignacio', ' de', ' la', ' Ll', 'ave', ' te', 'ix', 'k', 'oy', 'amp', 'an', ' wan', ' it', 'ech', ' …']`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

**Gemma 4** — 33 tokens, round-trip ✅
- ids: `[236824, 53582, 558, 8558, 38341, 10691, 558, 3469, 17829, 236747, 558, 53861, 236749, 1181, 24796, 36464, 197697, 569, 111851, 569, 759, 78733, 1478, 926, 1205, 236767, 1088, 1414, 508, 34713, 625, 7329, 7881]`
- tokens: `['W', 'eyi', '▁T', 'lan', 'awat', 'illi', '▁T', 'len', '▁Pow', 'i', '▁T', 'lal', 'n', 'ank', 'oton', 'alli', '▁Veracruz', '▁de', '▁Ignacio', '▁de', '▁la', '▁Ll', 'ave', '▁te', 'ix', 'k', 'oy', 'amp', 'an', '▁wan', '▁it', 'ech', '▁…']`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

**Meta Muse Glimmer** — 33 tokens, round-trip ✅
- ids: `[67, 48717, 350, 8558, 44978, 19988, 350, 3370, 375, 18934, 350, 49509, 90, 1285, 28944, 38769, 130788, 336, 119143, 336, 518, 74719, 687, 787, 1057, 87, 1468, 1594, 270, 50943, 536, 10260, 4410]`
- tokens: `['W', 'eyi', 'ĠT', 'lan', 'awat', 'illi', 'ĠT', 'len', 'ĠP', 'owi', 'ĠT', 'lal', 'n', 'ank', 'oton', 'alli', 'ĠVeracruz', 'Ġde', 'ĠIgnacio', 'Ġde', 'Ġla', 'ĠLl', 'ave', 'Ġte', 'ix', 'k', 'oy', 'amp', 'an', 'Ġwan', 'Ġit', 'ech', 'ĠâĢ¦']`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

**Mistral Large 3** — 34 tokens, round-trip ❌
- ids: `[1087, 3566, 1105, 1084, 9355, 54860, 20497, 1084, 5197, 1080, 27235, 126347, 77745, 2395, 28319, 45852, 13148, 95405, 1558, 28672, 16295, 3069, 1097, 1076, 8231, 4360, 2111, 1107, 2340, 2372, 1271, 12407, 1752, 1331]`
- tokens: `['W', 'ey', 'i', 'T', 'lan', 'awat', 'illi', 'T', 'len', 'P', 'owi', 'Tl', 'aln', 'ank', 'oton', 'alli', 'Ver', 'acruz', 'de', 'Ign', 'aci', 'odel', 'a', 'L', 'lav', 'ete', 'ix', 'k', 'oy', 'amp', 'an', 'wan', 'ite', 'ch']`
- decoded: `WeyiTlanawatilliTlenPowiTlalnankotonalliVeracruzdeIgnaciodelaLlaveteixkoyampanwanitech`

**Qwen3.8** — 34 tokens, round-trip ✅
- ids: `[54, 1155, 72, 345, 10399, 150446, 55254, 345, 2798, 22867, 72, 345, 75, 158190, 1140, 25025, 92480, 242027, 401, 218313, 401, 1147, 436, 189239, 979, 911, 74, 2181, 308, 822, 75095, 424, 4584, 4444]`
- tokens: `['W', 'ey', 'i', 'ĠT', 'lan', 'awat', 'illi', 'ĠT', 'len', 'ĠPow', 'i', 'ĠT', 'l', 'aln', 'ank', 'oton', 'alli', 'ĠVeracruz', 'Ġde', 'ĠIgnacio', 'Ġde', 'Ġla', 'ĠL', 'lave', 'Ġte', 'ix', 'k', 'oy', 'am', 'pan', 'Ġwan', 'Ġit', 'ech', 'ĠâĢ¦']`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

**DeepSeek-V4-Flash** — 37 tokens, round-trip ✅
- ids: `[57, 1431, 75, 330, 16934, 50209, 42284, 330, 6321, 26511, 75, 123739, 282, 80, 1981, 28368, 46452, 5948, 439, 68834, 392, 37228, 34380, 392, 847, 29561, 1835, 823, 1423, 77, 1260, 2030, 276, 72779, 436, 5430, 5532]`
- tokens: `['W', 'ey', 'i', 'ĠT', 'lan', 'awat', 'illi', 'ĠT', 'len', 'ĠPow', 'i', 'ĠTl', 'al', 'n', 'ank', 'oton', 'alli', 'ĠVer', 'ac', 'ruz', 'Ġde', 'ĠIgn', 'acio', 'Ġde', 'Ġla', 'ĠLl', 'ave', 'Ġte', 'ix', 'k', 'oy', 'amp', 'an', 'Ġwan', 'Ġit', 'ech', 'ĠâĢ¦']`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

**GLM-5.2** — 39 tokens, round-trip ✅
- ids: `[54, 1195, 72, 350, 10710, 672, 266, 56784, 350, 2892, 23540, 72, 350, 134277, 77, 1180, 25768, 94988, 6250, 580, 61883, 409, 33619, 35691, 409, 1187, 444, 75, 523, 1013, 941, 74, 2253, 309, 848, 77130, 432, 4737, 4593]`
- tokens: `['W', 'ey', 'i', 'ĠT', 'lan', 'aw', 'at', 'illi', 'ĠT', 'len', 'ĠPow', 'i', 'ĠT', 'lal', 'n', 'ank', 'oton', 'alli', 'ĠVer', 'ac', 'ruz', 'Ġde', 'ĠIgn', 'acio', 'Ġde', 'Ġla', 'ĠL', 'l', 'ave', 'Ġte', 'ix', 'k', 'oy', 'am', 'pan', 'Ġwan', 'Ġit', 'ech', 'ĠâĢ¦']`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

**Kimi K2.6** — 38 tokens, round-trip ✅
- ids: `[54, 2025, 72, 377, 44435, 266, 74093, 377, 5345, 31253, 72, 377, 75, 283, 77, 1730, 60459, 93031, 11313, 352, 114484, 511, 47964, 77172, 511, 2917, 102196, 626, 1294, 1274, 74, 1511, 2139, 279, 91831, 483, 9732, 13673]`
- tokens: `['W', 'ey', 'i', 'ĠT', 'lanaw', 'at', 'illi', 'ĠT', 'len', 'ĠPow', 'i', 'ĠT', 'l', 'al', 'n', 'ank', 'oton', 'alli', 'ĠVer', 'ac', 'ruz', 'Ġde', 'ĠIgn', 'acio', 'Ġde', 'Ġla', 'ĠLl', 'ave', 'Ġte', 'ix', 'k', 'oy', 'amp', 'an', 'Ġwan', 'Ġit', 'ech', 'ĠâĢ¦']`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

**NLLB-200** — 36 tokens, round-trip ❌
- ids: `[164620, 109, 22161, 2518, 8192, 109, 2429, 1920, 347, 109, 5977, 248063, 1699, 124, 5323, 25, 103904, 248080, 173435, 79, 18288, 169, 3907, 79, 82, 155, 123451, 172, 2538, 353, 10905, 809, 1749, 30, 32529, 622]`
- tokens: `['▁Weyi', '▁T', 'lana', 'wat', 'illi', '▁T', 'len', '▁Po', 'wi', '▁T', 'lal', 'n', 'ank', 'ot', 'onal', 'li', '▁Vera', 'c', 'ruz', '▁de', '▁Ig', 'na', 'cio', '▁de', '▁la', '▁L', 'lave', '▁te', 'ix', 'ko', 'yam', 'pan', '▁wan', '▁i', 'tech', '▁...']`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[90, 104, 124, 108, 35, 87, 111, 100, 113, 100, 122, 100, 119, 108, 111, 111, 108, 35, 87, 111, 104, 113, 35, 83, 114, 122, 108, 35, 87, 111, 100, 111, 113, 100, 113, 110, 114, 119, 114, 113] ...`
- tokens: `['W', 'e', 'y', 'i', ' ', 'T', 'l', 'a', 'n', 'a', 'w', 'a', 't', 'i', 'l', 'l', 'i', ' ', 'T', 'l', 'e', 'n', ' ', 'P', 'o', 'w', 'i', ' ', 'T', 'l', 'a', 'l', 'n', 'a', 'n', 'k', 'o', 't', 'o', 'n'] ...`
- decoded: `Weyi Tlanawatilli Tlen Powi Tlalnankotonalli Veracruz de Ignacio de la Llave teixkoyampan wan itech …`

---
### nch — Nāhuatlahtōlli

**Source text (first 100 chars):**
> NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…

**Tachiwin (ours)** — 41 tokens, round-trip ✅
- ids: `[6686, 4187, 1517, 11411, 328, 1022, 325, 20705, 19010, 4187, 1517, 11411, 328, 1022, 325, 20705, 933, 9687, 36938, 4167, 329, 9687, 36938, 4167, 1022, 1164, 1752, 4878, 6948, 3015, 3335, 1107, 552, 1209, 775, 13380, 1202, 704, 17355, 729] ...`
- tokens: `['NO', 'CH', 'IN', 'ANK', 'O', 'ĠT', 'L', 'ALI', 'ĠNO', 'CH', 'IN', 'ANK', 'O', 'ĠT', 'L', 'ALI', 'ĠP', 'AY', 'ANT', 'LA', 'P', 'AY', 'ANT', 'LA', 'ĠT', 'Ġla', 'uel', 'Ġyej', 'yek', 'tsi', 'jĠn', 'och', 'in', 'ank', 'oĠt', 'lali', ',Ġk', 'im', 'alakach', 'oj'] ...`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

**GPT-2** — 47 tokens, round-trip ✅
- ids: `[15285, 3398, 1268, 15154, 46, 24811, 1847, 40, 8005, 3398, 1268, 15154, 46, 24811, 1847, 40, 38444, 8643, 43, 2969, 4792, 8643, 13534, 309, 300, 559, 417, 9838, 73, 88, 988, 912, 2926, 645, 24658, 962, 78, 256, 75, 7344] ...`
- tokens: `['NO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'AL', 'I', 'ĠNO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'AL', 'I', 'ĠPAY', 'ANT', 'L', 'AP', 'AY', 'ANT', 'LA', 'ĠT', 'Ġl', 'au', 'el', 'Ġye', 'j', 'y', 'ek', 'ts', 'ij', 'Ġno', 'chin', 'ank', 'o', 'Ġt', 'l', 'ali'] ...`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 44 tokens, round-trip ✅
- ids: `[9173, 2198, 691, 16395, 46, 30715, 984, 40, 5782, 2198, 691, 16395, 46, 30715, 984, 40, 50477, 2891, 43, 2599, 3097, 2891, 18326, 350, 1208, 4088, 20043, 73, 88, 1247, 2641, 3251, 18268, 258, 93952, 30896, 8115, 11, 597, 2931] ...`
- tokens: `['NO', 'CH', 'IN', 'ANK', 'O', ' TL', 'AL', 'I', ' NO', 'CH', 'IN', 'ANK', 'O', ' TL', 'AL', 'I', ' PAY', 'ANT', 'L', 'AP', 'AY', 'ANT', 'LA', ' T', ' la', 'uel', ' ye', 'j', 'y', 'ek', 'ts', 'ij', ' noch', 'in', 'anko', ' tl', 'ali', ',', ' k', 'imal'] ...`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

**GPT-4o / GPT-5.x (o200k_base)** — 41 tokens, round-trip ✅
- ids: `[14695, 3583, 965, 25500, 46, 44846, 74878, 9319, 3583, 965, 25500, 46, 44846, 74878, 74438, 4769, 43, 2685, 4751, 4769, 11991, 353, 557, 4619, 9225, 45508, 886, 1561, 681, 7364, 258, 98490, 14348, 3010, 11, 372, 3882, 422, 678, 6276] ...`
- tokens: `['NO', 'CH', 'IN', 'ANK', 'O', ' TL', 'ALI', ' NO', 'CH', 'IN', 'ANK', 'O', ' TL', 'ALI', ' PAY', 'ANT', 'L', 'AP', 'AY', 'ANT', 'LA', ' T', ' la', 'uel', ' ye', 'jy', 'ek', 'ts', 'ij', ' noch', 'in', 'anko', ' tl', 'ali', ',', ' k', 'imal', 'ak', 'ach', 'oj'] ...`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[7018, 2293, 1204, 22608, 236806, 34147, 51700, 9424, 2293, 1204, 22608, 236806, 34147, 51700, 69979, 9071, 138268, 5790, 9071, 11319, 558, 759, 3154, 12444, 236804, 74818, 1412, 1636, 11596, 495, 86188, 68458, 3555, 236764, 620, 2836, 628, 813, 4315, 237064]`
- tokens: `['NO', 'CH', 'IN', 'ANK', 'O', '▁TL', 'ALI', '▁NO', 'CH', 'IN', 'ANK', 'O', '▁TL', 'ALI', '▁PAY', 'ANT', 'LAP', 'AY', 'ANT', 'LA', '▁T', '▁la', 'uel', '▁ye', 'j', 'yek', 'ts', 'ij', '▁noch', 'in', 'anko', '▁tl', 'ali', ',', '▁k', 'imal', 'ak', 'ach', 'oj', '…']`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[12235, 2995, 952, 30040, 59, 36022, 118935, 10309, 2995, 952, 30040, 59, 36022, 118935, 101134, 10264, 167475, 7056, 10264, 15208, 350, 518, 4591, 386, 11254, 55093, 1420, 1170, 9009, 259, 106809, 44506, 3669, 24, 383, 2728, 447, 680, 5114, 1456]`
- tokens: `['NO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'ALI', 'ĠNO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'ALI', 'ĠPAY', 'ANT', 'LAP', 'AY', 'ANT', 'LA', 'ĠT', 'Ġla', 'uel', 'Ġy', 'ej', 'yek', 'ts', 'ij', 'Ġnoch', 'in', 'anko', 'Ġtl', 'ali', ',', 'Ġk', 'imal', 'ak', 'ach', 'oj', 'âĢ¦']`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

**Mistral Large 3** — 41 tokens, round-trip ❌
- ids: `[16071, 7247, 3174, 58739, 6918, 1076, 4286, 3174, 1079, 7247, 3174, 58739, 6918, 1076, 4286, 9918, 25698, 5010, 35570, 6292, 25698, 5010, 35570, 3313, 86096, 1944, 9472, 126326, 2392, 2043, 45171, 1259, 2395, 1360, 1108, 4077, 29874, 5903, 1489, 1664] ...`
- tokens: `['NO', 'CH', 'IN', 'ANK', 'OT', 'L', 'AL', 'IN', 'O', 'CH', 'IN', 'ANK', 'OT', 'L', 'AL', 'IP', 'AY', 'AN', 'TL', 'AP', 'AY', 'AN', 'TL', 'AT', 'lau', 'ely', 'ej', 'yek', 'ts', 'ij', 'noch', 'in', 'ank', 'ot', 'l', 'ali', ',k', 'imal', 'ak', 'ach'] ...`
- decoded: `NOCHINANKOTLALINOCHINANKOTLALIPAYANTLAPAYANTLATlauelyejyektsijnochinankotlali,kimalakachoj`

**Qwen3.8** — 41 tokens, round-trip ✅
- ids: `[8725, 2080, 669, 15540, 46, 28648, 174010, 5486, 2080, 669, 15540, 46, 28648, 174010, 47716, 2731, 43, 2456, 2926, 2731, 17311, 345, 1147, 3866, 18886, 73, 156893, 2491, 3071, 17259, 258, 89655, 28822, 7705, 11, 580, 2768, 570, 595, 20612] ...`
- tokens: `['NO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'ALI', 'ĠNO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'ALI', 'ĠPAY', 'ANT', 'L', 'AP', 'AY', 'ANT', 'LA', 'ĠT', 'Ġla', 'uel', 'Ġye', 'j', 'yek', 'ts', 'ij', 'Ġnoch', 'in', 'anko', 'Ġtl', 'ali', ',', 'Ġk', 'imal', 'ak', 'ach', 'oj'] ...`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[13909, 5087, 1922, 38310, 49, 61031, 2570, 43, 10195, 5087, 1922, 38310, 49, 61031, 2570, 43, 109226, 15576, 46, 3973, 13836, 15576, 11318, 330, 847, 4722, 13965, 31451, 1465, 1648, 2047, 22135, 261, 1981, 81, 99481, 6457, 14, 473, 2291] ...`
- tokens: `['NO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'AL', 'I', 'ĠNO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'AL', 'I', 'ĠPAY', 'ANT', 'L', 'AP', 'AY', 'ANT', 'LA', 'ĠT', 'Ġla', 'uel', 'Ġye', 'jy', 'ek', 'ts', 'ij', 'Ġnoch', 'in', 'ank', 'o', 'Ġtl', 'ali', ',', 'Ġk', 'imal'] ...`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

**GLM-5.2** — 44 tokens, round-trip ✅
- ids: `[8993, 2149, 687, 15999, 46, 29503, 969, 40, 5664, 2149, 687, 15999, 46, 29503, 969, 40, 49060, 2821, 43, 2537, 3022, 2821, 17819, 350, 1187, 4000, 19441, 73, 88, 1225, 2576, 3172, 17764, 258, 92073, 29681, 7955, 11, 595, 2861] ...`
- tokens: `['NO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'AL', 'I', 'ĠNO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'AL', 'I', 'ĠPAY', 'ANT', 'L', 'AP', 'AY', 'ANT', 'LA', 'ĠT', 'Ġla', 'uel', 'Ġye', 'j', 'y', 'ek', 'ts', 'ij', 'Ġnoch', 'in', 'anko', 'Ġtl', 'ali', ',', 'Ġk', 'imal'] ...`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

**Kimi K2.6** — 40 tokens, round-trip ✅
- ids: `[15086, 3208, 890, 26643, 46, 56574, 96863, 10993, 3208, 890, 26643, 46, 56574, 96863, 102935, 4277, 162312, 4867, 4277, 21162, 377, 87259, 323, 22400, 72073, 1773, 1891, 3694, 1495, 57435, 150244, 54080, 10967, 11, 718, 5206, 732, 959, 6386, 4635]`
- tokens: `['NO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'ALI', 'ĠNO', 'CH', 'IN', 'ANK', 'O', 'ĠTL', 'ALI', 'ĠPAY', 'ANT', 'LAP', 'AY', 'ANT', 'LA', 'ĠT', 'Ġlau', 'el', 'Ġye', 'jy', 'ek', 'ts', 'ij', 'Ġno', 'chin', 'anko', 'Ġtl', 'ali', ',', 'Ġk', 'imal', 'ak', 'ach', 'oj', 'âĢ¦']`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

**NLLB-200** — 41 tokens, round-trip ❌
- ids: `[19996, 39601, 44, 3464, 75838, 154118, 84313, 19996, 39601, 44, 3464, 75838, 154118, 84313, 42110, 248219, 120200, 12355, 13153, 248219, 120200, 12355, 109, 18344, 60, 367, 29425, 2262, 171, 248086, 12501, 4362, 353, 2641, 25, 248079, 4333, 114663, 2009, 248086] ...`
- tokens: `['▁NO', 'CH', 'IN', 'AN', 'KO', '▁TL', 'ALI', '▁NO', 'CH', 'IN', 'AN', 'KO', '▁TL', 'ALI', '▁PA', 'Y', 'ANT', 'LA', 'PA', 'Y', 'ANT', 'LA', '▁T', '▁lau', 'el', '▁ye', 'jy', 'ekt', 'si', 'j', '▁noch', 'inan', 'ko', '▁tla', 'li', ',', '▁kim', 'alaka', 'cho', 'j'] ...`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[81, 82, 70, 75, 76, 81, 68, 81, 78, 82, 35, 87, 79, 68, 79, 76, 35, 81, 82, 70, 75, 76, 81, 68, 81, 78, 82, 35, 87, 79, 68, 79, 76, 35, 83, 68, 92, 68, 81, 87] ...`
- tokens: `['N', 'O', 'C', 'H', 'I', 'N', 'A', 'N', 'K', 'O', ' ', 'T', 'L', 'A', 'L', 'I', ' ', 'N', 'O', 'C', 'H', 'I', 'N', 'A', 'N', 'K', 'O', ' ', 'T', 'L', 'A', 'L', 'I', ' ', 'P', 'A', 'Y', 'A', 'N', 'T'] ...`
- decoded: `NOCHINANKO TLALI NOCHINANKO TLALI PAYANTLAPAYANTLA T lauel yejyektsij nochinanko tlali, kimalakachoj…`

---
### plo — Popoluca, Oluta

**Source text (first 100 chars):**
> Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…

**Tachiwin (ours)** — 44 tokens, round-trip ✅
- ids: `[333, 439, 395, 404, 5146, 361, 756, 1279, 2543, 2140, 1012, 1541, 952, 17683, 7059, 8054, 759, 1848, 18212, 28063, 897, 624, 1279, 2543, 2140, 6230, 958, 585, 31033, 1334, 60359, 32494, 359, 439, 395, 404, 348, 828, 439, 395] ...`
- tokens: `['T', 'á', 'µ', '¾', 'tit', 'p', 'aĠp', 'aca', 'uĠv', 'imp', 'iĠm', 'eÃ±', 'uĠt', 'uminĠ', 'paj', 'amĠn', 'uc', 'uĠp', 'ateĠt', 'uit', 'up', 'Ġp', 'aca', 'uĠv', 'imp', 'iĠju', 'Â´', 'co', 'paÂ´', 'cĠ', 'articuloĠ', 'taÂ´', 'n', 'á', 'µ', '¾', 'c', '.ĠT', 'á', 'µ'] ...`
- decoded: `Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…`

**GPT-2** — 54 tokens, round-trip ✅
- ids: `[51, 39611, 122, 83, 270, 8957, 23503, 559, 410, 11011, 72, 502, 12654, 84, 256, 7230, 279, 1228, 321, 299, 1229, 84, 279, 378, 256, 5013, 929, 23503, 559, 410, 11011, 72, 7544, 18265, 22163, 64, 18265, 66, 17251, 43348] ...`
- tokens: `['T', 'áµ', '¾', 't', 'it', 'pa', 'Ġpac', 'au', 'Ġv', 'imp', 'i', 'Ġme', 'Ã±', 'u', 'Ġt', 'umin', 'Ġp', 'aj', 'am', 'Ġn', 'uc', 'u', 'Ġp', 'ate', 'Ġt', 'uit', 'up', 'Ġpac', 'au', 'Ġv', 'imp', 'i', 'Ġju', 'Â´', 'cop', 'a', 'Â´', 'c', 'Ġartic', 'ulo'] ...`
- decoded: `Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 52 tokens, round-trip ✅
- ids: `[51, 157, 113, 122, 17330, 6733, 23744, 2933, 37257, 2554, 757, 5771, 84, 259, 10318, 91710, 309, 308, 1791, 84, 281, 349, 259, 3159, 455, 23744, 2933, 37257, 2554, 10479, 29211, 38828, 64, 29211, 66, 28664, 8938, 9637, 29211, 77] ...`
- tokens: `['T', '�', '�', '�', 'tit', 'pa', ' pac', 'au', ' vim', 'pi', ' me', 'ñ', 'u', ' t', 'umin', ' paj', 'am', ' n', 'uc', 'u', ' p', 'ate', ' t', 'uit', 'up', ' pac', 'au', ' vim', 'pi', ' ju', '´', 'cop', 'a', '´', 'c', ' artic', 'ulo', ' ta', '´', 'n'] ...`
- decoded: `Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…`

**GPT-4o / GPT-5.x (o200k_base)** — 49 tokens, round-trip ✅
- ids: `[51, 157, 113, 122, 102796, 3899, 14124, 753, 54487, 3455, 668, 1871, 84, 260, 12276, 54645, 313, 16784, 84, 103471, 260, 2136, 817, 14124, 753, 54487, 3455, 6522, 14737, 66, 17838, 14737, 66, 178758, 2868, 14737, 77, 157, 113, 122] ...`
- tokens: `['T', '�', '�', '�', 'tit', 'pa', ' pac', 'au', ' vim', 'pi', ' me', 'ñ', 'u', ' t', 'umin', ' paj', 'am', ' nuc', 'u', ' pate', ' t', 'uit', 'up', ' pac', 'au', ' vim', 'pi', ' ju', '´', 'c', 'opa', '´', 'c', ' articulo', ' ta', '´', 'n', '�', '�', '�'] ...`
- decoded: `Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…`

**Gemma 4** — 49 tokens, round-trip ✅
- ids: `[236774, 463, 419, 428, 28555, 4423, 14366, 826, 566, 45532, 786, 237168, 236756, 494, 5343, 55993, 546, 538, 68346, 121544, 494, 3848, 1048, 14366, 826, 566, 45532, 6496, 239111, 22752, 236746, 239111, 236755, 186804, 5787, 239111, 236749, 463, 419, 428] ...`
- tokens: `['T', '<0xE1>', '<0xB5>', '<0xBE>', 'tit', 'pa', '▁pac', 'au', '▁v', 'impi', '▁me', 'ñ', 'u', '▁t', 'umin', '▁paj', 'am', '▁n', 'ucu', '▁pate', '▁t', 'uit', 'up', '▁pac', 'au', '▁v', 'impi', '▁ju', '´', 'cop', 'a', '´', 'c', '▁articulo', '▁ta', '´', 'n', '<0xE1>', '<0xB5>', '<0xBE>'] ...`
- decoded: `Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…`

**Meta Muse Glimmer** — 47 tokens, round-trip ✅
- ids: `[64, 114532, 135, 90297, 4467, 11767, 1072, 61634, 3113, 768, 2261, 97, 260, 6884, 82480, 316, 10707, 97, 96418, 4370, 283, 449, 11767, 1072, 61634, 3113, 6604, 23900, 79, 31854, 23900, 79, 38608, 6610, 4832, 23900, 90, 114532, 135, 79] ...`
- tokens: `['T', 'áµ', '¾', 'tit', 'pa', 'Ġpac', 'au', 'Ġvim', 'pi', 'Ġme', 'Ã±', 'u', 'Ġt', 'umin', 'Ġpaj', 'am', 'Ġnuc', 'u', 'Ġpate', 'Ġtu', 'it', 'up', 'Ġpac', 'au', 'Ġvim', 'pi', 'Ġju', 'Â´', 'c', 'opa', 'Â´', 'c', 'Ġartic', 'ulo', 'Ġta', 'Â´', 'n', 'áµ', '¾', 'c'] ...`
- decoded: `Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…`

**Mistral Large 3** — 35 tokens, round-trip ❌
- ids: `[1084, 58245, 127910, 1413, 25794, 14244, 1721, 1241, 1341, 8654, 1112, 2146, 1325, 1110, 2359, 1982, 1269, 39098, 3111, 1695, 1413, 25794, 14244, 18076, 1180, 97000, 1180, 27567, 20550, 6178, 1180, 35800, 6847, 1110, 72585]`
- tokens: `['T', 'tit', 'pap', 'ac', 'auv', 'imp', 'ime', 'ñ', 'ut', 'umin', 'p', 'aj', 'am', 'n', 'uc', 'up', 'at', 'etu', 'itu', 'pp', 'ac', 'auv', 'imp', 'iju', '´', 'copa', '´', 'cart', 'icul', 'ota', '´', 'nc', '.T', 'n', 'puts']`
- decoded: `Ttitpapacauvimpimeñutuminpajamnucupatetuituppacauvimpiju´copa´carticulota´nc.Tnputs`

**Qwen3.8** — 50 tokens, round-trip ✅
- ids: `[51, 157, 113, 122, 16409, 6387, 22181, 2770, 34962, 2413, 728, 5476, 84, 259, 9810, 87493, 308, 307, 164168, 217032, 259, 2983, 446, 22181, 2770, 34962, 2413, 9961, 27199, 36479, 64, 27199, 66, 26670, 8498, 9171, 27199, 77, 157, 113] ...`
- tokens: `['T', 'á', 'µ', '¾', 'tit', 'pa', 'Ġpac', 'au', 'Ġvim', 'pi', 'Ġme', 'Ã±', 'u', 'Ġt', 'umin', 'Ġpaj', 'am', 'Ġn', 'ucu', 'Ġpate', 'Ġt', 'uit', 'up', 'Ġpac', 'au', 'Ġvim', 'pi', 'Ġju', 'Â´', 'cop', 'a', 'Â´', 'c', 'Ġartic', 'ulo', 'Ġta', 'Â´', 'n', 'á', 'µ'] ...`
- decoded: `Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…`

**DeepSeek-V4-Flash** — 54 tokens, round-trip ✅
- ids: `[54, 160, 116, 125, 127195, 6256, 23510, 1751, 374, 328, 5976, 678, 5119, 87, 8746, 261, 97841, 356, 313, 1497, 87, 280, 434, 259, 4202, 1425, 23510, 1751, 374, 328, 5976, 9810, 18636, 69, 41291, 18636, 69, 2981, 14377, 7875] ...`
- tokens: `['T', 'á', 'µ', '¾', 'tit', 'pa', 'Ġpac', 'au', 'Ġv', 'im', 'pi', 'Ġme', 'Ã±', 'u', 'Ġtum', 'in', 'Ġpaj', 'am', 'Ġn', 'uc', 'u', 'Ġp', 'ate', 'Ġt', 'uit', 'up', 'Ġpac', 'au', 'Ġv', 'im', 'pi', 'Ġju', 'Â´', 'c', 'opa', 'Â´', 'c', 'Ġartic', 'ulo', 'Ġta'] ...`
- decoded: `Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…`

**GLM-5.2** — 52 tokens, round-trip ✅
- ids: `[51, 157, 113, 122, 16884, 6595, 22833, 2863, 35975, 2493, 752, 5653, 84, 259, 10105, 89861, 309, 308, 1754, 84, 281, 349, 259, 3083, 454, 22833, 2863, 35975, 2493, 10262, 28014, 37532, 64, 28014, 66, 27472, 8762, 9446, 28014, 77] ...`
- tokens: `['T', 'á', 'µ', '¾', 'tit', 'pa', 'Ġpac', 'au', 'Ġvim', 'pi', 'Ġme', 'Ã±', 'u', 'Ġt', 'umin', 'Ġpaj', 'am', 'Ġn', 'uc', 'u', 'Ġp', 'ate', 'Ġt', 'uit', 'up', 'Ġpac', 'au', 'Ġvim', 'pi', 'Ġju', 'Â´', 'cop', 'a', 'Â´', 'c', 'Ġartic', 'ulo', 'Ġta', 'Â´', 'n'] ...`
- decoded: `Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…`

**Kimi K2.6** — 48 tokens, round-trip ✅
- ids: `[51, 22036, 122, 116700, 10679, 56677, 1187, 48761, 7661, 1019, 13740, 84, 258, 14308, 114237, 336, 19551, 84, 286, 410, 258, 5641, 771, 56677, 1187, 48761, 7661, 14592, 36557, 66, 48474, 36557, 66, 46265, 21535, 17653, 36557, 77, 22036, 122] ...`
- tokens: `['T', 'áµ', '¾', 'tit', 'pa', 'Ġpac', 'au', 'Ġvim', 'pi', 'Ġme', 'Ã±', 'u', 'Ġt', 'umin', 'Ġpaj', 'am', 'Ġnuc', 'u', 'Ġp', 'ate', 'Ġt', 'uit', 'up', 'Ġpac', 'au', 'Ġvim', 'pi', 'Ġju', 'Â´', 'c', 'opa', 'Â´', 'c', 'Ġartic', 'ulo', 'Ġta', 'Â´', 'n', 'áµ', '¾'] ...`
- decoded: `Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…`

**NLLB-200** — 44 tokens, round-trip ❌
- ids: `[109, 3, 23147, 273, 308, 91019, 27, 27193, 239, 15119, 4443, 12, 308, 3521, 713, 1107, 16142, 334, 36, 384, 308, 91019, 27, 27193, 1185, 77190, 248080, 4538, 77190, 248080, 31563, 1090, 133, 77190, 248063, 3, 248080, 248075, 109, 3] ...`
- tokens: `['▁T', '<unk>', 'tit', 'pa', '▁pa', 'cau', '▁v', 'impi', '▁me', 'ñu', '▁tum', 'in', '▁pa', 'jam', '▁nu', 'cu', '▁pate', '▁tu', 'it', 'up', '▁pa', 'cau', '▁v', 'impi', '▁ju', '▁́', 'c', 'opa', '▁́', 'c', '▁artic', 'ulo', '▁ta', '▁́', 'n', '<unk>', 'c', '.', '▁T', '<unk>'] ...`
- decoded: `T<unk>titpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju ́copa ́c articulo ta ́n<unk…`

**ByT5 (pure byte-level)** — 113 tokens, round-trip ✅
- ids: `[87, 228, 184, 193, 119, 108, 119, 115, 100, 35, 115, 100, 102, 100, 120, 35, 121, 108, 112, 115, 108, 35, 112, 104, 198, 180, 120, 35, 119, 120, 112, 108, 113, 35, 115, 100, 109, 100, 112, 35] ...`
- tokens: `['T', 'á', 'µ', '¾', 't', 'i', 't', 'p', 'a', ' ', 'p', 'a', 'c', 'a', 'u', ' ', 'v', 'i', 'm', 'p', 'i', ' ', 'm', 'e', 'Ã', '±', 'u', ' ', 't', 'u', 'm', 'i', 'n', ' ', 'p', 'a', 'j', 'a', 'm', ' '] ...`
- decoded: `Tᵾtitpa pacau vimpi meñu tumin pajam nucu pate tuitup pacau vimpi ju´copa´c articulo ta´nᵾc. Tᵾnputs…`

---
### otm — Nyuhu

**Source text (first 100 chars):**
> Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…

**Tachiwin (ours)** — 42 tokens, round-trip ✅
- ids: `[26304, 1053, 1550, 502, 577, 865, 1145, 679, 1256, 5343, 351, 4531, 956, 653, 1353, 1550, 502, 577, 865, 1145, 730, 11969, 4015, 541, 11803, 1033, 13765, 5518, 624, 3987, 562, 958, 54270, 734, 713, 29294, 11240, 8459, 548, 13554] ...`
- tokens: `['Nuy', 'aĠg', 'aÌł', 'Ġ', 'âĢĻ', 'th', 'oĠy', 'Ã¤', 'Ġng', 'Ã¼nĠ', 'f', 'Ã¤d', 'Ã¯', 'Ġx', 'iĠg', 'aÌł', 'Ġ', 'âĢĻ', 'th', 'oĠy', 'aĠm', 'Ã¤nĠ', 'mÃ¤', 'nĠ', 'hoĠg', 'eĠj', 'ayaĠp', 'eÂ´', 'Ġp', 'uĠku', 'at', 'Â´', 'iĠgat', 'Ġh', 'o,Ġ', 'yaĠd', 'Ã¤Ġh', 'yon', 'iĠ', 'Ã¤Ġx'] ...`
- decoded: `Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…`

**GPT-2** — 62 tokens, round-trip ✅
- ids: `[45, 84, 3972, 31986, 136, 254, 564, 247, 400, 78, 331, 11033, 23370, 9116, 77, 277, 11033, 67, 26884, 2124, 72, 31986, 136, 254, 564, 247, 400, 78, 21349, 285, 11033, 77, 285, 11033, 77, 8169, 4903, 474, 11729, 613] ...`
- tokens: `['N', 'u', 'ya', 'Ġga', 'Ì', 'ł', 'ĠâĢ', 'Ļ', 'th', 'o', 'Ġy', 'Ã¤', 'Ġng', 'Ã¼', 'n', 'Ġf', 'Ã¤', 'd', 'Ã¯', 'Ġx', 'i', 'Ġga', 'Ì', 'ł', 'ĠâĢ', 'Ļ', 'th', 'o', 'Ġya', 'Ġm', 'Ã¤', 'n', 'Ġm', 'Ã¤', 'n', 'Ġho', 'Ġge', 'Ġj', 'aya', 'Ġpe'] ...`
- decoded: `Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 51 tokens, round-trip ✅
- ids: `[45, 45644, 13819, 136, 254, 18217, 339, 78, 379, 2357, 7933, 16461, 282, 31975, 38672, 38690, 13819, 136, 254, 18217, 339, 78, 13835, 296, 15492, 296, 15492, 11640, 3980, 503, 12874, 1069, 29211, 18757, 37700, 266, 29211, 72, 342, 266] ...`
- tokens: `['N', 'uya', ' ga', '�', '�', ' ’', 'th', 'o', ' y', 'ä', ' ng', 'ün', ' f', 'äd', 'ï', ' xi', ' ga', '�', '�', ' ’', 'th', 'o', ' ya', ' m', 'än', ' m', 'än', ' ho', ' ge', ' j', 'aya', ' pe', '´', ' pu', ' ku', 'at', '´', 'i', ' g', 'at'] ...`
- decoded: `Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…`

**GPT-4o / GPT-5.x (o200k_base)** — 44 tokens, round-trip ✅
- ids: `[36273, 2090, 6666, 136, 254, 9556, 39676, 342, 450, 1657, 4515, 285, 24329, 9954, 26869, 6666, 136, 254, 9556, 39676, 2289, 118738, 118738, 2021, 1741, 441, 5094, 1045, 14737, 2923, 101501, 14737, 72, 31975, 2021, 11, 2289, 97543, 7537, 7415] ...`
- tokens: `['Nu', 'ya', ' ga', '�', '�', ' ’', 'tho', ' y', 'ä', ' ng', 'ün', ' f', 'äd', 'ï', ' xi', ' ga', '�', '�', ' ’', 'tho', ' ya', ' män', ' män', ' ho', ' ge', ' j', 'aya', ' pe', '´', ' pu', ' kuat', '´', 'i', ' gat', ' ho', ',', ' ya', ' dä', ' hy', 'oni'] ...`
- decoded: `Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…`

**Gemma 4** — 42 tokens, round-trip ✅
- ids: `[43868, 2373, 11557, 246452, 14679, 52214, 570, 236970, 3375, 5701, 517, 37147, 238527, 40702, 11557, 246452, 14679, 52214, 4334, 198923, 198923, 3920, 2676, 673, 4451, 1022, 239111, 6001, 80407, 239111, 236747, 55917, 3920, 236764, 4334, 220256, 5362, 9487, 23840, 1123] ...`
- tokens: `['Nu', 'ya', '▁ga', '̠', '▁’', 'tho', '▁y', 'ä', '▁ng', 'ün', '▁f', 'äd', 'ï', '▁xi', '▁ga', '̠', '▁’', 'tho', '▁ya', '▁män', '▁män', '▁ho', '▁ge', '▁j', 'aya', '▁pe', '´', '▁pu', '▁kuat', '´', 'i', '▁gat', '▁ho', ',', '▁ya', '▁dä', '▁hy', 'oni', '▁ä', '▁x'] ...`
- decoded: `Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[58, 32392, 10454, 147, 254, 15171, 89207, 386, 688, 1306, 3993, 288, 24745, 14323, 39010, 10454, 147, 254, 15171, 89207, 4851, 122757, 122757, 2097, 2211, 493, 5199, 1382, 23900, 2727, 62782, 23900, 85, 65955, 2097, 24, 4851, 159016, 7685, 9104] ...`
- tokens: `['N', 'uya', 'Ġga', 'Ì', 'ł', 'ĠâĢĻ', 'tho', 'Ġy', 'Ã¤', 'Ġng', 'Ã¼n', 'Ġf', 'Ã¤d', 'Ã¯', 'Ġxi', 'Ġga', 'Ì', 'ł', 'ĠâĢĻ', 'tho', 'Ġya', 'ĠmÃ¤n', 'ĠmÃ¤n', 'Ġho', 'Ġge', 'Ġj', 'aya', 'Ġpe', 'Â´', 'Ġpu', 'Ġkuat', 'Â´', 'i', 'Ġgat', 'Ġho', ',', 'Ġya', 'ĠdÃ¤', 'Ġhy', 'oni'] ...`
- decoded: `Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…`

**Mistral Large 3** — 42 tokens, round-trip ❌
- ids: `[1078, 5739, 1393, 1682, 2340, 1228, 1716, 1252, 107295, 1228, 1100, 1239, 1120, 1351, 1682, 2340, 1325, 1228, 36406, 1228, 3556, 1500, 9472, 1417, 5799, 1180, 1112, 28458, 1269, 1180, 1351, 1682, 1111, 15277, 1332, 1228, 16713, 8982, 1228, 1120] ...`
- tokens: `['N', 'uy', 'ag', 'ath', 'oy', 'ä', 'ng', 'ü', 'nf', 'ä', 'd', 'ï', 'x', 'ig', 'ath', 'oy', 'am', 'ä', 'nm', 'ä', 'nh', 'og', 'ej', 'ay', 'ape', '´', 'p', 'uku', 'at', '´', 'ig', 'ath', 'o', ',y', 'ad', 'ä', 'hy', 'oni', 'ä', 'x'] ...`
- decoded: `Nuyagathoyängünfädïxigathoyamänmänhogejayape´pukuat´igatho,yadähyoniäxän`

**Qwen3.8** — 46 tokens, round-trip ✅
- ids: `[45, 43066, 13121, 136, 254, 17216, 337, 78, 374, 2230, 7531, 15601, 281, 29862, 36328, 36346, 13121, 136, 254, 17216, 337, 78, 13135, 175654, 175654, 11058, 3762, 492, 12227, 1016, 27199, 17714, 174084, 27199, 72, 190509, 11058, 11, 13135, 235101] ...`
- tokens: `['N', 'uya', 'Ġga', 'Ì', 'ł', 'ĠâĢĻ', 'th', 'o', 'Ġy', 'Ã¤', 'Ġng', 'Ã¼n', 'Ġf', 'Ã¤d', 'Ã¯', 'Ġxi', 'Ġga', 'Ì', 'ł', 'ĠâĢĻ', 'th', 'o', 'Ġya', 'ĠmÃ¤n', 'ĠmÃ¤n', 'Ġho', 'Ġge', 'Ġj', 'aya', 'Ġpe', 'Â´', 'Ġpu', 'Ġkuat', 'Â´', 'i', 'Ġgat', 'Ġho', ',', 'Ġya', 'ĠdÃ¤'] ...`
- decoded: `Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…`

**DeepSeek-V4-Flash** — 49 tokens, round-trip ✅
- ids: `[79203, 4789, 35051, 139, 257, 13399, 463, 81, 383, 1419, 16819, 16092, 285, 36212, 16709, 44357, 35051, 139, 257, 13399, 463, 81, 13639, 292, 8243, 292, 8243, 10825, 3590, 597, 10237, 1098, 18636, 11749, 113137, 18636, 75, 94072, 10825, 14] ...`
- tokens: `['Nu', 'ya', 'Ġga', 'Ì', 'ł', 'ĠâĢĻ', 'th', 'o', 'Ġy', 'Ã¤', 'Ġng', 'Ã¼n', 'Ġf', 'Ã¤d', 'Ã¯', 'Ġxi', 'Ġga', 'Ì', 'ł', 'ĠâĢĻ', 'th', 'o', 'Ġya', 'Ġm', 'Ã¤n', 'Ġm', 'Ã¤n', 'Ġho', 'Ġge', 'Ġj', 'aya', 'Ġpe', 'Â´', 'Ġpu', 'Ġkuat', 'Â´', 'i', 'Ġgat', 'Ġho', ','] ...`
- decoded: `Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…`

**GLM-5.2** — 47 tokens, round-trip ✅
- ids: `[45, 44286, 13501, 151488, 17718, 339, 78, 379, 2305, 7777, 16060, 282, 30750, 37377, 37395, 13501, 151488, 17718, 339, 78, 13517, 138158, 138158, 11381, 3893, 502, 12583, 1051, 28014, 18227, 36412, 266, 28014, 72, 342, 266, 11381, 11, 13517, 294] ...`
- tokens: `['N', 'uya', 'Ġga', 'Ìł', 'ĠâĢĻ', 'th', 'o', 'Ġy', 'Ã¤', 'Ġng', 'Ã¼n', 'Ġf', 'Ã¤d', 'Ã¯', 'Ġxi', 'Ġga', 'Ìł', 'ĠâĢĻ', 'th', 'o', 'Ġya', 'ĠmÃ¤n', 'ĠmÃ¤n', 'Ġho', 'Ġge', 'Ġj', 'aya', 'Ġpe', 'Â´', 'Ġpu', 'Ġku', 'at', 'Â´', 'i', 'Ġg', 'at', 'Ġho', ',', 'Ġya', 'Ġd'] ...`
- decoded: `Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…`

**Kimi K2.6** — 52 tokens, round-trip ✅
- ids: `[45, 89738, 33482, 136, 254, 29354, 417, 78, 364, 4466, 14816, 28853, 285, 4466, 67, 44187, 51021, 33482, 136, 254, 29354, 417, 78, 21676, 300, 31332, 300, 31332, 22177, 6886, 712, 11378, 1557, 36557, 44021, 33843, 266, 36557, 72, 365] ...`
- tokens: `['N', 'uya', 'Ġga', 'Ì', 'ł', 'ĠâĢĻ', 'th', 'o', 'Ġy', 'Ã¤', 'Ġng', 'Ã¼n', 'Ġf', 'Ã¤', 'd', 'Ã¯', 'Ġxi', 'Ġga', 'Ì', 'ł', 'ĠâĢĻ', 'th', 'o', 'Ġya', 'Ġm', 'Ã¤n', 'Ġm', 'Ã¤n', 'Ġho', 'Ġge', 'Ġj', 'aya', 'Ġpe', 'Â´', 'Ġpu', 'Ġku', 'at', 'Â´', 'i', 'Ġg'] ...`
- decoded: `Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…`

**NLLB-200** — 42 tokens, round-trip ❌
- ids: `[3615, 115, 362, 254725, 248059, 3, 161577, 96875, 175, 1093, 85492, 248072, 248654, 3512, 362, 254725, 248059, 3, 161577, 160, 52598, 52598, 414, 664, 171072, 628, 77190, 1350, 5045, 77190, 248062, 6077, 414, 248079, 160, 21941, 4016, 442, 5544, 397] ...`
- tokens: `['▁Nu', 'ya', '▁ga', '̠', '▁', '<unk>', 'tho', '▁yä', '▁ng', 'ün', '▁fä', 'd', 'ï', '▁xi', '▁ga', '̠', '▁', '<unk>', 'tho', '▁ya', '▁män', '▁män', '▁ho', '▁ge', '▁jaya', '▁pe', '▁́', '▁pu', '▁kuat', '▁́', 'i', '▁gat', '▁ho', ',', '▁ya', '▁dä', '▁hy', 'oni', '▁ä', '▁x'] ...`
- decoded: `Nuya ga̠ <unk>tho yä ngün fädï xi ga̠ <unk>tho ya män män ho ge jaya pe ́ pu kuat ́i gat ho, ya dä h…`

**ByT5 (pure byte-level)** — 120 tokens, round-trip ✅
- ids: `[81, 120, 124, 100, 35, 106, 100, 207, 163, 35, 229, 131, 156, 119, 107, 114, 35, 124, 198, 167, 35, 113, 106, 198, 191, 113, 35, 105, 198, 167, 103, 198, 178, 35, 123, 108, 35, 106, 100, 207] ...`
- tokens: `['N', 'u', 'y', 'a', ' ', 'g', 'a', 'Ì', '\xa0', ' ', 'â', '\x80', '\x99', 't', 'h', 'o', ' ', 'y', 'Ã', '¤', ' ', 'n', 'g', 'Ã', '¼', 'n', ' ', 'f', 'Ã', '¤', 'd', 'Ã', '¯', ' ', 'x', 'i', ' ', 'g', 'a', 'Ì'] ...`
- decoded: `Nuya ga̠ ’tho yä ngün fädï xi ga̠ ’tho ya män män ho ge jaya pe´ pu kuat´i gat ho, ya dä hyoni ä xän…`

---
### otq — Ñhöñhö

**Source text (first 100 chars):**
> Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…

**Tachiwin (ours)** — 39 tokens, round-trip ✅
- ids: `[320, 1357, 4195, 1111, 29154, 8176, 6345, 53359, 1129, 363, 746, 24588, 13773, 700, 9816, 10237, 577, 919, 6369, 1607, 6872, 10076, 6674, 591, 933, 1791, 16959, 622, 12963, 839, 711, 2409, 47295, 577, 1960, 304, 9316, 14482, 1506]`
- tokens: `['G', 'iĠp', 'Ã³h', 'Ã¹', 'Ġtem', 'Ã©Ġr', 'aĠth', 'ÃºhÃºĠ', 'âĢĺ', 'r', 'aâĢĻ', 'naĠraĠ', 'xen', 'iĠn', 'Ã³âĢĻ', 'Ã³Ġm', 'âĢĻ', 'Ã¨', 'hni', '.ĠD', 'Ã³m', 'e.ĠH', 'aim', 'Ã©', 'ĠP', 'ereĠ', 'Gar', 'si', 'yaĠk', 'all', 'eĠt', 'Ãºh', 'niĠm', 'âĢĻ', 'edeĠ', '7', 'ĠNd', 'Ã¨nt', 'âĢ¦']`
- decoded: `Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…`

**GPT-2** — 61 tokens, round-trip ✅
- ids: `[33704, 279, 10205, 71, 127, 117, 2169, 2634, 2179, 294, 21356, 71, 21356, 564, 246, 430, 447, 247, 2616, 2179, 27132, 72, 299, 10205, 447, 247, 10205, 285, 447, 247, 14064, 71, 8461, 13, 360, 10205, 1326, 13, 367, 1385] ...`
- tokens: `['Gi', 'Ġp', 'Ã³', 'h', 'Ã', '¹', 'Ġtem', 'Ã©', 'Ġra', 'Ġth', 'Ãº', 'h', 'Ãº', 'ĠâĢ', 'ĺ', 'ra', 'âĢ', 'Ļ', 'na', 'Ġra', 'Ġxen', 'i', 'Ġn', 'Ã³', 'âĢ', 'Ļ', 'Ã³', 'Ġm', 'âĢ', 'Ļ', 'Ã¨', 'h', 'ni', '.', 'ĠD', 'Ã³', 'me', '.', 'ĠH', 'aim'] ...`
- decoded: `Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 54 tokens, round-trip ✅
- ids: `[47941, 281, 1832, 71, 15273, 1592, 978, 15473, 270, 6792, 71, 6792, 3451, 969, 529, 3458, 15473, 865, 34229, 308, 1832, 529, 1832, 296, 529, 4558, 71, 7907, 13, 423, 1832, 2727, 13, 473, 2706, 978, 73578, 480, 61114, 7911] ...`
- tokens: `['Gi', ' p', 'ó', 'h', 'ù', ' tem', 'é', ' ra', ' th', 'ú', 'h', 'ú', ' ‘', 'ra', '’', 'na', ' ra', ' x', 'eni', ' n', 'ó', '’', 'ó', ' m', '’', 'è', 'h', 'ni', '.', ' D', 'ó', 'me', '.', ' H', 'aim', 'é', ' Pere', ' G', 'arsi', 'ya'] ...`
- decoded: `Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…`

**GPT-4o / GPT-5.x (o200k_base)** — 50 tokens, round-trip ✅
- ids: `[49130, 58048, 71, 3702, 1589, 377, 4409, 176970, 71, 1042, 2476, 614, 438, 1503, 4409, 1215, 5572, 21942, 438, 531, 284, 66357, 71, 1906, 13, 415, 531, 1047, 13, 487, 4441, 377, 71658, 499, 1904, 19422, 372, 6369, 23846, 71] ...`
- tokens: `['Gi', ' pó', 'h', 'ù', ' tem', 'é', ' ra', ' thú', 'h', 'ú', ' ‘', 'ra', '’', 'na', ' ra', ' x', 'eni', ' nó', '’', 'ó', ' m', '’è', 'h', 'ni', '.', ' D', 'ó', 'me', '.', ' H', 'aim', 'é', ' Pere', ' G', 'ars', 'iya', ' k', 'alle', ' tú', 'h'] ...`
- decoded: `Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…`

**Gemma 4** — 51 tokens, round-trip ✅
- ids: `[25710, 58826, 236754, 237414, 1481, 236859, 1459, 104497, 236754, 237066, 2141, 601, 236858, 1789, 1459, 1123, 9257, 12388, 236858, 236916, 520, 236858, 237022, 236754, 3598, 236761, 622, 236916, 1336, 236761, 640, 2646, 236859, 54704, 667, 1731, 21814, 620, 4965, 32869] ...`
- tokens: `['Gi', '▁pó', 'h', 'ù', '▁tem', 'é', '▁ra', '▁thú', 'h', 'ú', '▁‘', 'ra', '’', 'na', '▁ra', '▁x', 'eni', '▁nó', '’', 'ó', '▁m', '’', 'è', 'h', 'ni', '.', '▁D', 'ó', 'me', '.', '▁H', 'aim', 'é', '▁Pere', '▁G', 'ars', 'iya', '▁k', 'alle', '▁tú'] ...`
- decoded: `Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…`

**Meta Muse Glimmer** — 49 tokens, round-trip ✅
- ids: `[24911, 47345, 84, 2908, 1443, 397, 1288, 59058, 84, 1270, 3187, 356, 158350, 1288, 831, 7602, 8318, 524, 507, 287, 41308, 84, 1690, 26, 401, 507, 1099, 26, 465, 4722, 397, 52984, 477, 2196, 14835, 383, 4087, 36520, 84, 1690] ...`
- tokens: `['Gi', 'ĠpÃ³', 'h', 'Ã¹', 'Ġtem', 'Ã©', 'Ġra', 'ĠthÃº', 'h', 'Ãº', 'ĠâĢĺ', 'ra', 'âĢĻna', 'Ġra', 'Ġx', 'eni', 'ĠnÃ³', 'âĢĻ', 'Ã³', 'Ġm', 'âĢĻÃ¨', 'h', 'ni', '.', 'ĠD', 'Ã³', 'me', '.', 'ĠH', 'aim', 'Ã©', 'ĠPere', 'ĠG', 'ars', 'iya', 'Ġk', 'alle', 'ĠtÃº', 'h', 'ni'] ...`
- decoded: `Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…`

**Mistral Large 3** — 44 tokens, round-trip ❌
- ids: `[1071, 1586, 1243, 1104, 1249, 66376, 1233, 1114, 1682, 1250, 1104, 1250, 1931, 1277, 2753, 93583, 1243, 1243, 1109, 1232, 1104, 2729, 5226, 1243, 1804, 12015, 4238, 1233, 1080, 1441, 1071, 2575, 5077, 1489, 30049, 1250, 7014, 1329, 4436, 1055] ...`
- tokens: `['G', 'ip', 'ó', 'h', 'ù', 'tem', 'é', 'r', 'ath', 'ú', 'h', 'ú', 'ran', 'ar', 'ax', 'enin', 'ó', 'ó', 'm', 'è', 'h', 'ni', '.D', 'ó', 'me', '.H', 'aim', 'é', 'P', 'ere', 'G', 'ars', 'iy', 'ak', 'allet', 'ú', 'hn', 'im', 'ede', '7'] ...`
- decoded: `Gipóhùtemérathúhúranaraxeninóómèhni.Dóme.HaiméPereGarsiyakalletúhnimede7Ndènt`

**Qwen3.8** — 51 tokens, round-trip ✅
- ids: `[45276, 156939, 71, 14495, 1507, 933, 14681, 172052, 71, 6445, 3260, 926, 515, 3267, 14681, 830, 32029, 169891, 515, 1731, 295, 515, 4311, 71, 7505, 13, 414, 1731, 2573, 13, 462, 2553, 933, 70018, 469, 57988, 7509, 580, 4892, 86148] ...`
- tokens: `['Gi', 'ĠpÃ³', 'h', 'Ã¹', 'Ġtem', 'Ã©', 'Ġra', 'ĠthÃº', 'h', 'Ãº', 'ĠâĢĺ', 'ra', 'âĢĻ', 'na', 'Ġra', 'Ġx', 'eni', 'ĠnÃ³', 'âĢĻ', 'Ã³', 'Ġm', 'âĢĻ', 'Ã¨', 'h', 'ni', '.', 'ĠD', 'Ã³', 'me', '.', 'ĠH', 'aim', 'Ã©', 'ĠPere', 'ĠG', 'arsi', 'ya', 'Ġk', 'alle', 'ĠtÃº'] ...`
- decoded: `Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…`

**DeepSeek-V4-Flash** — 54 tokens, round-trip ✅
- ids: `[46380, 280, 1109, 74, 8841, 2059, 619, 1163, 315, 4180, 74, 4180, 2096, 337, 442, 2720, 1163, 1527, 31374, 313, 1109, 442, 1109, 292, 442, 2666, 74, 5787, 16, 420, 1109, 2083, 16, 437, 3038, 619, 37219, 489, 1933, 24356] ...`
- tokens: `['Gi', 'Ġp', 'Ã³', 'h', 'Ã¹', 'Ġtem', 'Ã©', 'Ġra', 'Ġth', 'Ãº', 'h', 'Ãº', 'ĠâĢĺ', 'ra', 'âĢĻ', 'na', 'Ġra', 'Ġx', 'eni', 'Ġn', 'Ã³', 'âĢĻ', 'Ã³', 'Ġm', 'âĢĻ', 'Ã¨', 'h', 'ni', '.', 'ĠD', 'Ã³', 'me', '.', 'ĠH', 'aim', 'Ã©', 'ĠPere', 'ĠG', 'ars', 'iya'] ...`
- decoded: `Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…`

**GLM-5.2** — 51 tokens, round-trip ✅
- ids: `[46553, 136329, 71, 14914, 1562, 963, 15110, 145959, 71, 6654, 3369, 956, 527, 3376, 15110, 856, 32969, 128446, 527, 1794, 296, 527, 4458, 71, 7751, 13, 422, 1794, 2660, 13, 472, 2640, 963, 71922, 479, 59596, 7755, 595, 5054, 88478] ...`
- tokens: `['Gi', 'ĠpÃ³', 'h', 'Ã¹', 'Ġtem', 'Ã©', 'Ġra', 'ĠthÃº', 'h', 'Ãº', 'ĠâĢĺ', 'ra', 'âĢĻ', 'na', 'Ġra', 'Ġx', 'eni', 'ĠnÃ³', 'âĢĻ', 'Ã³', 'Ġm', 'âĢĻ', 'Ã¨', 'h', 'ni', '.', 'ĠD', 'Ã³', 'me', '.', 'ĠH', 'aim', 'Ã©', 'ĠPere', 'ĠG', 'arsi', 'ya', 'Ġk', 'alle', 'ĠtÃº'] ...`
- decoded: `Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…`

**Kimi K2.6** — 55 tokens, round-trip ✅
- ids: `[59353, 286, 3752, 71, 27055, 7252, 1941, 5011, 332, 9654, 71, 9654, 4286, 1461, 553, 4768, 5011, 1288, 34505, 326, 3752, 553, 3752, 300, 553, 7792, 71, 8746, 13, 522, 3752, 3185, 13, 602, 4394, 1941, 61762, 603, 2347, 19605] ...`
- tokens: `['Gi', 'Ġp', 'Ã³', 'h', 'Ã¹', 'Ġtem', 'Ã©', 'Ġra', 'Ġth', 'Ãº', 'h', 'Ãº', 'ĠâĢĺ', 'ra', 'âĢĻ', 'na', 'Ġra', 'Ġx', 'eni', 'Ġn', 'Ã³', 'âĢĻ', 'Ã³', 'Ġm', 'âĢĻ', 'Ã¨', 'h', 'ni', '.', 'ĠD', 'Ã³', 'me', '.', 'ĠH', 'aim', 'Ã©', 'ĠPere', 'ĠG', 'ars', 'iya'] ...`
- decoded: `Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…`

**NLLB-200** — 44 tokens, round-trip ❌
- ids: `[6809, 29966, 248074, 248742, 2145, 248132, 409, 58608, 78804, 248059, 3, 92, 3, 169, 409, 397, 430, 2630, 3, 248179, 6, 3, 12527, 240, 248075, 192865, 338, 248075, 1644, 75, 248132, 115108, 17309, 13161, 236240, 4020, 97932, 6, 3, 1226] ...`
- tokens: `['▁Gi', '▁pó', 'h', 'ù', '▁tem', 'é', '▁ra', '▁thú', 'hú', '▁', '<unk>', 'ra', '<unk>', 'na', '▁ra', '▁x', 'eni', '▁nó', '<unk>', 'ó', '▁m', '<unk>', 'èh', 'ni', '.', '▁Dó', 'me', '.', '▁Ha', 'im', 'é', '▁Pere', '▁Gar', 'siya', '▁kalle', '▁tú', 'hni', '▁m', '<unk>', 'ede'] ...`
- decoded: `Gi póhù temé ra thúhú <unk>ra<unk>na ra xeni nó<unk>ó m<unk>èhni. Dóme. Haimé Pere Garsiya kalle túh…`

**ByT5 (pure byte-level)** — 125 tokens, round-trip ✅
- ids: `[74, 108, 35, 115, 198, 182, 107, 198, 188, 35, 119, 104, 112, 198, 172, 35, 117, 100, 35, 119, 107, 198, 189, 107, 198, 189, 35, 229, 131, 155, 117, 100, 229, 131, 156, 113, 100, 35, 117, 100] ...`
- tokens: `['G', 'i', ' ', 'p', 'Ã', '³', 'h', 'Ã', '¹', ' ', 't', 'e', 'm', 'Ã', '©', ' ', 'r', 'a', ' ', 't', 'h', 'Ã', 'º', 'h', 'Ã', 'º', ' ', 'â', '\x80', '\x98', 'r', 'a', 'â', '\x80', '\x99', 'n', 'a', ' ', 'r', 'a'] ...`
- decoded: `Gi póhù temé ra thúhú ‘ra’na ra xeni nó’ó m’èhni. Dóme. Haimé Pere Garsiya kalle túhni m’ede 7 Ndènt…`

---
### ppi — Paipai

**Source text (first 100 chars):**
> Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…

**Tachiwin (ours)** — 42 tokens, round-trip ✅
- ids: `[19896, 965, 25467, 358, 411, 525, 27730, 356, 550, 294, 2712, 621, 550, 639, 3688, 26991, 621, 368, 1150, 13069, 1317, 49793, 818, 2230, 668, 1135, 3065, 17084, 734, 1138, 931, 3527, 808, 368, 1434, 975, 357, 33531, 554, 4076] ...`
- tokens: `['Quint', 'o.', '-ĠK', 'm', 'Å', 'ķ', 'aayĠ', 'k', 'ch', '-', 'cha', 'ab', 'ch', 'Ġk', 'ajm', 'ukĠk', 'ab', 'w', 'iĠch', 'ajanĠ', 'pa', 'aĠjas', 'pu', 'yp', 'ay', 'mĠ', 'eĠÃ±', 'match', 'Ġh', 'aĠw', 'ich', 'Ġbu', 'yu', 'w', 'uĠch', 'ub', 'l', 'wiy', 'Ġt', 'rr'] ...`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

**GPT-2** — 51 tokens, round-trip ✅
- ids: `[4507, 20424, 7874, 509, 76, 129, 243, 64, 323, 479, 354, 12, 11693, 397, 354, 479, 1228, 76, 2724, 479, 397, 37686, 442, 1228, 272, 279, 7252, 474, 5126, 84, 4464, 323, 76, 304, 6184, 109, 15699, 387, 266, 488] ...`
- tokens: `['Qu', 'into', '.-', 'ĠK', 'm', 'Å', 'ķ', 'a', 'ay', 'Ġk', 'ch', '-', 'cha', 'ab', 'ch', 'Ġk', 'aj', 'm', 'uk', 'Ġk', 'ab', 'wi', 'Ġch', 'aj', 'an', 'Ġp', 'aa', 'Ġj', 'asp', 'u', 'yp', 'ay', 'm', 'Ġe', 'ĠÃ', '±', 'match', 'Ġha', 'Ġw', 'ich'] ...`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 46 tokens, round-trip ✅
- ids: `[2232, 18614, 12898, 93582, 129, 243, 64, 352, 597, 331, 12, 6583, 370, 331, 597, 1662, 76, 3178, 75095, 17043, 523, 97386, 281, 5418, 503, 300, 5701, 1100, 352, 76, 384, 1717, 109, 6481, 6520, 71467, 3780, 43210, 84, 523] ...`
- tokens: `['Qu', 'into', '.-', ' Km', '�', '�', 'a', 'ay', ' k', 'ch', '-', 'cha', 'ab', 'ch', ' k', 'aj', 'm', 'uk', ' kab', 'wi', ' ch', 'ajan', ' p', 'aa', ' j', 'as', 'pu', 'yp', 'ay', 'm', ' e', ' �', '�', 'match', ' ha', ' wich', ' buy', 'uw', 'u', ' ch'] ...`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

**GPT-4o / GPT-5.x (o200k_base)** — 41 tokens, round-trip ✅
- ids: `[2231, 14020, 14121, 77935, 129, 243, 64, 356, 372, 332, 163177, 378, 332, 15156, 76, 1160, 17074, 7491, 549, 44750, 96128, 43733, 5112, 1785, 356, 76, 319, 47973, 14893, 2472, 194343, 3877, 6600, 84, 549, 2949, 86, 3403, 498, 2366] ...`
- tokens: `['Qu', 'into', '.-', ' Km', '�', '�', 'a', 'ay', ' k', 'ch', '-cha', 'ab', 'ch', ' kaj', 'm', 'uk', ' kab', 'wi', ' ch', 'ajan', ' paa', ' jas', 'pu', 'yp', 'ay', 'm', ' e', ' ñ', 'match', ' ha', ' wich', ' buy', 'uw', 'u', ' ch', 'ubl', 'w', 'iy', ' tr', 'rc'] ...`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

**Gemma 4** — 39 tokens, round-trip ✅
- ids: `[3285, 15040, 4862, 81362, 243761, 236746, 571, 620, 574, 236772, 4936, 596, 574, 31986, 165399, 23546, 10718, 677, 38718, 146880, 54962, 8028, 1775, 571, 236757, 545, 131079, 10480, 678, 162379, 3717, 31417, 236756, 158421, 37142, 4336, 719, 1916, 237064]`
- tokens: `['Qu', 'into', '.-', '▁Km', 'ŕ', 'a', 'ay', '▁k', 'ch', '-', 'cha', 'ab', 'ch', '▁kaj', 'muk', '▁kab', 'wi', '▁ch', 'ajan', '▁paa', '▁jas', 'pu', 'yp', 'ay', 'm', '▁e', '▁ñ', 'match', '▁ha', '▁wich', '▁buy', 'uw', 'u', '▁chub', 'lw', 'iy', '▁tr', 'rc', '…']`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

**Meta Muse Glimmer** — 41 tokens, round-trip ✅
- ids: `[1120, 14119, 9860, 44404, 134993, 77, 409, 383, 334, 25, 3420, 378, 334, 35087, 189608, 29249, 5754, 522, 59839, 3091, 77, 39990, 4418, 1598, 409, 89, 325, 131440, 19938, 2818, 179121, 7354, 8557, 97, 522, 3567, 99, 3002, 531, 1983] ...`
- tokens: `['Qu', 'into', '.-', 'ĠKm', 'Åķ', 'a', 'ay', 'Ġk', 'ch', '-', 'cha', 'ab', 'ch', 'Ġkaj', 'muk', 'Ġkab', 'wi', 'Ġch', 'ajan', 'Ġpa', 'a', 'Ġjas', 'pu', 'yp', 'ay', 'm', 'Ġe', 'ĠÃ±', 'match', 'Ġha', 'Ġwich', 'Ġbuy', 'uw', 'u', 'Ġch', 'ubl', 'w', 'iy', 'Ġtr', 'rc'] ...`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

**Mistral Large 3** — 37 tokens, round-trip ❌
- ids: `[6605, 13702, 1046, 10451, 1831, 1417, 1107, 1331, 1045, 4202, 1401, 1331, 79036, 1109, 2699, 1107, 1401, 22780, 65694, 5142, 59410, 4301, 2493, 1417, 1804, 1241, 20957, 96335, 1521, 67914, 43754, 2399, 3745, 1119, 5077, 1571, 2908]`
- tokens: `['Qu', 'into', '.', '-K', 'ma', 'ay', 'k', 'ch', '-', 'cha', 'ab', 'ch', 'kaj', 'm', 'uk', 'k', 'ab', 'wich', 'ajan', 'pa', 'ajas', 'pu', 'yp', 'ay', 'me', 'ñ', 'match', 'haw', 'ich', 'buy', 'uw', 'uch', 'ubl', 'w', 'iy', 'tr', 'rc']`
- decoded: `Quinto.-Kmaaykch-chaabchkajmukkabwichajanpaajaspuypaymeñmatchhawichbuyuwuchublwiytrrc`

**Qwen3.8** — 44 tokens, round-trip ✅
- ids: `[2114, 17583, 12249, 89290, 129, 243, 64, 347, 580, 329, 12, 6245, 365, 329, 164149, 76, 3001, 71478, 16143, 509, 92958, 280, 5137, 175268, 5409, 1047, 347, 76, 378, 1624, 109, 6146, 6185, 67986, 3569, 40716, 84, 509, 386, 55143] ...`
- tokens: `['Qu', 'into', '.-', 'ĠKm', 'Å', 'ķ', 'a', 'ay', 'Ġk', 'ch', '-', 'cha', 'ab', 'ch', 'Ġkaj', 'm', 'uk', 'Ġkab', 'wi', 'Ġch', 'ajan', 'Ġp', 'aa', 'Ġjas', 'pu', 'yp', 'ay', 'm', 'Ġe', 'ĠÃ', '±', 'match', 'Ġha', 'Ġwich', 'Ġbuy', 'uw', 'u', 'Ġch', 'ub', 'lw'] ...`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[4100, 23418, 9824, 93036, 132, 246, 67, 386, 473, 348, 10670, 67, 425, 348, 50178, 79, 2104, 41464, 11775, 537, 62996, 93213, 597, 11170, 87, 3094, 386, 79, 312, 110007, 50374, 535, 281, 616, 6097, 18052, 87, 537, 2881, 89] ...`
- tokens: `['Qu', 'into', '.-', 'ĠKm', 'Å', 'ķ', 'a', 'ay', 'Ġk', 'ch', '-ch', 'a', 'ab', 'ch', 'Ġkaj', 'm', 'uk', 'Ġkab', 'wi', 'Ġch', 'ajan', 'Ġpaa', 'Ġj', 'asp', 'u', 'yp', 'ay', 'm', 'Ġe', 'ĠÃ±', 'match', 'Ġha', 'Ġw', 'ich', 'Ġbuy', 'uw', 'u', 'Ġch', 'ubl', 'w'] ...`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

**GLM-5.2** — 44 tokens, round-trip ✅
- ids: `[2183, 18094, 12606, 91705, 152975, 64, 352, 595, 331, 12, 6447, 370, 331, 595, 1630, 76, 3101, 73421, 16615, 521, 95479, 281, 5305, 141558, 5584, 1082, 352, 76, 384, 1683, 109, 6347, 6386, 69842, 3695, 41872, 84, 521, 392, 56669] ...`
- tokens: `['Qu', 'into', '.-', 'ĠKm', 'Åķ', 'a', 'ay', 'Ġk', 'ch', '-', 'cha', 'ab', 'ch', 'Ġk', 'aj', 'm', 'uk', 'Ġkab', 'wi', 'Ġch', 'ajan', 'Ġp', 'aa', 'Ġjas', 'pu', 'yp', 'ay', 'm', 'Ġe', 'ĠÃ', '±', 'match', 'Ġha', 'Ġwich', 'Ġbuy', 'uw', 'u', 'Ġch', 'ub', 'lw'] ...`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

**Kimi K2.6** — 46 tokens, round-trip ✅
- ids: `[3655, 28222, 26790, 1040, 76, 129, 243, 64, 385, 718, 409, 8585, 132398, 409, 53612, 76, 4756, 44066, 27382, 650, 109637, 286, 7028, 712, 314, 5657, 2047, 385, 76, 350, 3648, 109, 13903, 10612, 284, 969, 4385, 43367, 84, 650] ...`
- tokens: `['Qu', 'into', '.-', 'ĠK', 'm', 'Å', 'ķ', 'a', 'ay', 'Ġk', 'ch', '-ch', 'aab', 'ch', 'Ġkaj', 'm', 'uk', 'Ġkab', 'wi', 'Ġch', 'ajan', 'Ġp', 'aa', 'Ġj', 'as', 'pu', 'yp', 'ay', 'm', 'Ġe', 'ĠÃ', '±', 'match', 'Ġha', 'Ġw', 'ich', 'Ġbuy', 'uw', 'u', 'Ġch'] ...`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

**NLLB-200** — 43 tokens, round-trip ❌
- ids: `[2353, 6387, 33571, 98, 248070, 251937, 248060, 88, 8, 65, 248105, 896, 476, 65, 3021, 108910, 3524, 347, 1774, 2075, 16459, 16985, 1531, 9928, 88, 248070, 23, 2407, 2853, 65, 245, 91427, 548, 1928, 893, 228, 519, 248069, 63958, 296] ...`
- tokens: `['▁Qu', 'into', '.-', '▁K', 'm', 'ŕ', 'a', 'ay', '▁k', 'ch', '-', 'cha', 'ab', 'ch', '▁kaj', 'muk', '▁kab', 'wi', '▁cha', 'jan', '▁paa', '▁jas', 'pu', 'yp', 'ay', 'm', '▁e', '▁ñ', 'mat', 'ch', '▁ha', '▁wich', '▁bu', 'yu', 'wu', '▁ch', 'ub', 'l', 'wiy', '▁tr'] ...`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

**ByT5 (pure byte-level)** — 105 tokens, round-trip ✅
- ids: `[84, 120, 108, 113, 119, 114, 49, 48, 35, 78, 112, 200, 152, 100, 100, 124, 35, 110, 102, 107, 48, 102, 107, 100, 100, 101, 102, 107, 35, 110, 100, 109, 112, 120, 110, 35, 110, 100, 101, 122] ...`
- tokens: `['Q', 'u', 'i', 'n', 't', 'o', '.', '-', ' ', 'K', 'm', 'Å', '\x95', 'a', 'a', 'y', ' ', 'k', 'c', 'h', '-', 'c', 'h', 'a', 'a', 'b', 'c', 'h', ' ', 'k', 'a', 'j', 'm', 'u', 'k', ' ', 'k', 'a', 'b', 'w'] ...`
- decoded: `Quinto.- Kmŕaay kch-chaabch kajmuk kabwi chajan paa jaspuypaym e ñmatch ha wich buyuwu chublwiy trrc…`

---
### pmq — Xi'iuy

**Source text (first 100 chars):**
> Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…

**Tachiwin (ours)** — 43 tokens, round-trip ✅
- ids: `[4869, 13299, 29810, 6934, 1296, 3236, 1884, 1525, 3442, 546, 653, 10148, 7937, 546, 46624, 1515, 62496, 3442, 4385, 3442, 10893, 2593, 7561, 9174, 882, 659, 1103, 1045, 882, 7924, 3442, 54743, 1762, 366, 857, 832, 574, 796, 36345, 546] ...`
- tokens: `['Ku', 'anduĠn', 'ÉĽp', 'ĠlaêŀĮ', 'me', 'Ìĥ', 'ĠyĠ', 'bu', 'ÌĢ', 'êŀĮ', 'Ġx', 'iki', 'É¨ÌĢ', 'êŀĮ', 'Ġgama', 'yĠn', 'iĠnj', 'ÌĢ', 'uêŀĮu', 'ÌĢ', 'ĠnêŀĮ', 'sib', 'atĠn', 'êŀĮm', 'ang', 'Ġl', 'uĠk', 'eĠm', 'ang', 'Ġru', 'ÌĢ', 'êŀĮĠk', 'êŀĮi', 'u', 'ÉĽ', 'tĠ', 'deĠ', 'bi', 'uÌĢ', 'êŀĮ'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…`

**GPT-2** — 86 tokens, round-trip ✅
- ids: `[41733, 392, 84, 299, 133, 249, 79, 8591, 166, 252, 234, 1326, 136, 225, 331, 809, 136, 222, 166, 252, 234, 2124, 5580, 133, 101, 136, 222, 166, 252, 234, 9106, 323, 37628, 299, 73, 136, 222, 84, 166, 252] ...`
- tokens: `['Ku', 'and', 'u', 'Ġn', 'É', 'Ľ', 'p', 'Ġla', 'ê', 'ŀ', 'Į', 'me', 'Ì', 'ĥ', 'Ġy', 'Ġbu', 'Ì', 'Ģ', 'ê', 'ŀ', 'Į', 'Ġx', 'iki', 'É', '¨', 'Ì', 'Ģ', 'ê', 'ŀ', 'Į', 'Ġgam', 'ay', 'Ġni', 'Ġn', 'j', 'Ì', 'Ģ', 'u', 'ê', 'ŀ'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 79 tokens, round-trip ✅
- ids: `[42, 84, 438, 84, 308, 133, 249, 79, 1208, 166, 252, 234, 2727, 136, 225, 379, 1048, 97649, 166, 252, 234, 865, 7723, 133, 101, 97649, 166, 252, 234, 9192, 352, 13080, 37185, 97649, 84, 166, 252, 234, 84, 97649] ...`
- tokens: `['K', 'u', 'and', 'u', ' n', '�', '�', 'p', ' la', '�', '�', '�', 'me', '�', '�', ' y', ' bu', '̀', '�', '�', '�', ' x', 'iki', '�', '�', '̀', '�', '�', '�', ' gam', 'ay', ' ni', ' nj', '̀', 'u', '�', '�', '�', 'u', '̀'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…`

**GPT-4o / GPT-5.x (o200k_base)** — 73 tokens, round-trip ✅
- ids: `[48108, 58331, 297, 14887, 79, 557, 166, 252, 234, 1047, 52279, 342, 1188, 23168, 166, 252, 234, 1215, 5368, 133, 101, 23168, 166, 252, 234, 6579, 356, 2565, 8979, 23168, 84, 166, 252, 234, 84, 23168, 297, 166, 252, 234] ...`
- tokens: `['Ku', 'andu', ' n', 'ɛ', 'p', ' la', '�', '�', '�', 'me', '̃', ' y', ' bu', '̀', '�', '�', '�', ' x', 'iki', '�', '�', '̀', '�', '�', '�', ' gam', 'ay', ' ni', ' nj', '̀', 'u', '�', '�', '�', 'u', '̀', ' n', '�', '�', '�'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…`

**Gemma 4** — 52 tokens, round-trip ✅
- ids: `[62466, 92795, 538, 239578, 236758, 759, 243265, 1336, 240810, 570, 1197, 239101, 243265, 1123, 5681, 247958, 239101, 243265, 16942, 571, 4962, 17842, 150306, 243265, 236756, 239101, 538, 243265, 236751, 68587, 538, 243265, 165708, 9538, 1596, 14695, 6920, 239101, 243265, 620] ...`
- tokens: `['Ku', 'andu', '▁n', 'ɛ', 'p', '▁la', 'ꞌ', 'me', '̃', '▁y', '▁bu', '̀', 'ꞌ', '▁x', 'iki', 'ɨ', '̀', 'ꞌ', '▁gam', 'ay', '▁ni', '▁nj', '̀u', 'ꞌ', 'u', '̀', '▁n', 'ꞌ', 's', 'ibat', '▁n', 'ꞌ', 'mang', '▁lu', '▁ke', '▁mang', '▁ru', '̀', 'ꞌ', '▁k'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…`

**Meta Muse Glimmer** — 71 tokens, round-trip ✅
- ids: `[90906, 85760, 307, 97450, 92, 518, 177, 252, 234, 1099, 34922, 386, 1395, 21043, 177, 252, 234, 831, 5493, 144, 114, 21043, 177, 252, 234, 19395, 409, 5737, 9359, 155375, 177, 252, 234, 97, 21043, 307, 177, 252, 234, 95] ...`
- tokens: `['Ku', 'andu', 'Ġn', 'ÉĽ', 'p', 'Ġla', 'ê', 'ŀ', 'Į', 'me', 'Ìĥ', 'Ġy', 'Ġbu', 'ÌĢ', 'ê', 'ŀ', 'Į', 'Ġx', 'iki', 'É', '¨', 'ÌĢ', 'ê', 'ŀ', 'Į', 'Ġgam', 'ay', 'Ġni', 'Ġnj', 'ÌĢu', 'ê', 'ŀ', 'Į', 'u', 'ÌĢ', 'Ġn', 'ê', 'ŀ', 'Į', 's'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…`

**Mistral Large 3** — 27 tokens, round-trip ❌
- ids: `[100574, 1421, 1384, 1497, 1509, 27362, 2428, 1552, 1351, 1325, 1417, 80174, 5517, 6679, 50178, 36406, 46235, 2699, 1356, 1533, 1649, 3757, 1341, 1558, 8283, 3099, 1241]`
- tokens: `['Ku', 'and', 'un', 'pl', 'ame', 'yb', 'ux', 'ik', 'ig', 'am', 'ay', 'nin', 'ju', 'uns', 'ibat', 'nm', 'angl', 'uk', 'em', 'ang', 'ru', 'ki', 'ut', 'de', 'bi', 'ura', 'ñ']`
- decoded: `Kuandunplameybuxikigamayninjuunsibatnmanglukemangrukiutdebiurañ`

**Qwen3.8** — 72 tokens, round-trip ❌
- ids: `[209403, 189067, 307, 133, 249, 79, 1147, 166, 252, 234, 76, 149602, 374, 162905, 166, 252, 234, 830, 7330, 133, 101, 93213, 166, 252, 234, 8743, 347, 12421, 34891, 93213, 84, 166, 252, 234, 14495, 307, 166, 252, 234, 82] ...`
- tokens: `['Ku', 'andu', 'Ġn', 'É', 'Ľ', 'p', 'Ġla', 'ê', 'ŀ', 'Į', 'm', 'áº½', 'Ġy', 'ĠbÃ¹', 'ê', 'ŀ', 'Į', 'Ġx', 'iki', 'É', '¨', 'ÌĢ', 'ê', 'ŀ', 'Į', 'Ġgam', 'ay', 'Ġni', 'Ġnj', 'ÌĢ', 'u', 'ê', 'ŀ', 'Į', 'Ã¹', 'Ġn', 'ê', 'ŀ', 'Į', 's'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…`

**DeepSeek-V4-Flash** — 73 tokens, round-trip ✅
- ids: `[93279, 458, 87, 313, 34324, 82, 847, 169, 255, 237, 2083, 59436, 383, 1689, 45345, 169, 255, 237, 1527, 10234, 136, 104, 45345, 169, 255, 237, 109461, 6157, 63181, 45345, 87, 169, 255, 237, 87, 45345, 313, 169, 255, 237] ...`
- tokens: `['Ku', 'and', 'u', 'Ġn', 'ÉĽ', 'p', 'Ġla', 'ê', 'ŀ', 'Į', 'me', 'Ìĥ', 'Ġy', 'Ġbu', 'ÌĢ', 'ê', 'ŀ', 'Į', 'Ġx', 'iki', 'É', '¨', 'ÌĢ', 'ê', 'ŀ', 'Į', 'Ġgamay', 'Ġni', 'Ġnj', 'ÌĢ', 'u', 'ê', 'ŀ', 'Į', 'u', 'ÌĢ', 'Ġn', 'ê', 'ŀ', 'Į'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…`

**GLM-5.2** — 75 tokens, round-trip ✅
- ids: `[42, 84, 437, 84, 308, 153826, 79, 1187, 166, 252, 234, 2660, 151459, 379, 1031, 95739, 166, 252, 234, 856, 7570, 153839, 95739, 166, 252, 234, 9012, 352, 12782, 35903, 95739, 84, 166, 252, 234, 84, 95739, 308, 166, 252] ...`
- tokens: `['K', 'u', 'and', 'u', 'Ġn', 'ÉĽ', 'p', 'Ġla', 'ê', 'ŀ', 'Į', 'me', 'Ìĥ', 'Ġy', 'Ġbu', 'ÌĢ', 'ê', 'ŀ', 'Į', 'Ġx', 'iki', 'É¨', 'ÌĢ', 'ê', 'ŀ', 'Į', 'Ġgam', 'ay', 'Ġni', 'Ġnj', 'ÌĢ', 'u', 'ê', 'ŀ', 'Į', 'u', 'ÌĢ', 'Ġn', 'ê', 'ŀ'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…`

**Kimi K2.6** — 75 tokens, round-trip ✅
- ids: `[121981, 516, 84, 326, 117139, 79, 2917, 166, 252, 234, 3185, 136, 225, 364, 1361, 71043, 166, 252, 234, 1288, 10719, 133, 101, 71043, 166, 252, 234, 79386, 13126, 40577, 71043, 84, 166, 252, 234, 84, 71043, 326, 166, 252] ...`
- tokens: `['Ku', 'and', 'u', 'Ġn', 'ÉĽ', 'p', 'Ġla', 'ê', 'ŀ', 'Į', 'me', 'Ì', 'ĥ', 'Ġy', 'Ġbu', 'ÌĢ', 'ê', 'ŀ', 'Į', 'Ġx', 'iki', 'É', '¨', 'ÌĢ', 'ê', 'ŀ', 'Į', 'Ġgamay', 'Ġni', 'Ġnj', 'ÌĢ', 'u', 'ê', 'ŀ', 'Į', 'u', 'ÌĢ', 'Ġn', 'ê', 'ŀ'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…`

**NLLB-200** — 44 tokens, round-trip ❌
- ids: `[1335, 3219, 2587, 248077, 82, 252109, 235966, 35, 53231, 252109, 397, 947, 251793, 249193, 252109, 94440, 158, 1083, 249193, 248068, 252109, 248742, 160123, 171, 2465, 160123, 25857, 873, 264, 1990, 51, 248742, 252109, 8, 252109, 34579, 31337, 79, 330, 248742] ...`
- tokens: `['▁Ku', 'andu', '▁nɛ', 'p', '▁la', 'ꞌ', 'mẽ', '▁y', '▁bù', 'ꞌ', '▁x', 'iki', 'ɨ', '̀', 'ꞌ', '▁gamay', '▁ni', '▁nj', '̀', 'u', 'ꞌ', 'ù', '▁nꞌ', 'si', 'bat', '▁nꞌ', 'mang', '▁lu', '▁ke', '▁mang', '▁r', 'ù', 'ꞌ', '▁k', 'ꞌ', 'iu', 'ɛt', '▁de', '▁bi', 'ù'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ...`

**ByT5 (pure byte-level)** — 132 tokens, round-trip ✅
- ids: `[78, 120, 100, 113, 103, 120, 35, 113, 204, 158, 115, 35, 111, 100, 237, 161, 143, 112, 104, 207, 134, 35, 124, 35, 101, 120, 207, 131, 237, 161, 143, 35, 123, 108, 110, 108, 204, 171, 207, 131] ...`
- tokens: `['K', 'u', 'a', 'n', 'd', 'u', ' ', 'n', 'É', '\x9b', 'p', ' ', 'l', 'a', 'ê', '\x9e', '\x8c', 'm', 'e', 'Ì', '\x83', ' ', 'y', ' ', 'b', 'u', 'Ì', '\x80', 'ê', '\x9e', '\x8c', ' ', 'x', 'i', 'k', 'i', 'É', '¨', 'Ì', '\x80'] ...`
- decoded: `Kuandu nɛp laꞌmẽ y bùꞌ xikiɨ̀ꞌ gamay ni nj̀uꞌù nꞌsibat nꞌmang lu ke mang rùꞌ kꞌiuɛt de biùꞌ rañ…`

---
### pbs — Xi'oi

**Source text (first 100 chars):**
> kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …

**Tachiwin (ours)** — 42 tokens, round-trip ✅
- ids: `[707, 9380, 676, 11464, 294, 860, 634, 716, 16591, 860, 653, 10551, 577, 14016, 11703, 1099, 1354, 1369, 584, 37305, 652, 659, 22225, 4283, 945, 577, 721, 621, 570, 676, 19279, 652, 604, 1154, 18744, 882, 721, 621, 3470, 716] ...`
- tokens: `['ku', 'puĠ', 'seĠ', 'kad', '-', 'ep', 'Ġb', 'um', 'âĢĻej', 'ep', 'Ġx', 'ily', 'âĢĻ', 'eĠseĠ', 'maĠn', 'ats', 'ja', 'uĠb', 'ad', '-i', 'ut', 'Ġl', 'juâĢĻ', 'uĠma', 'iÃ±', 'âĢĻ', 'Ġr', 'ab', 'uĠ', 'seĠ', 'lut', 'ut', 'Ġs', 'tik', 'iu', 'ang', 'Ġr', 'ab', 'uĠl', 'um'] ...`
- decoded: `kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …`

**GPT-2** — 55 tokens, round-trip ✅
- ids: `[74, 929, 84, 384, 479, 324, 12, 538, 39564, 447, 247, 68, 73, 538, 2124, 813, 447, 247, 68, 384, 17266, 299, 1381, 73, 559, 2089, 12, 72, 315, 300, 14396, 447, 247, 84, 285, 1872, 12654, 447, 247, 27998] ...`
- tokens: `['k', 'up', 'u', 'Ġse', 'Ġk', 'ad', '-', 'ep', 'Ġbum', 'âĢ', 'Ļ', 'e', 'j', 'ep', 'Ġx', 'ily', 'âĢ', 'Ļ', 'e', 'Ġse', 'Ġma', 'Ġn', 'ats', 'j', 'au', 'Ġbad', '-', 'i', 'ut', 'Ġl', 'ju', 'âĢ', 'Ļ', 'u', 'Ġm', 'ai', 'Ã±', 'âĢ', 'Ļ', 'Ġrab'] ...`
- decoded: `kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 44 tokens, round-trip ✅
- ids: `[74, 455, 84, 513, 69144, 12, 752, 73974, 529, 36568, 752, 865, 1570, 67870, 513, 7643, 308, 1900, 73, 2933, 3958, 18064, 332, 326, 8783, 529, 84, 17154, 5771, 529, 31674, 84, 513, 63922, 332, 357, 7723, 69710, 31674, 84] ...`
- tokens: `['k', 'up', 'u', ' se', ' kad', '-', 'ep', ' bum', '’', 'ej', 'ep', ' x', 'ily', '’e', ' se', ' ma', ' n', 'ats', 'j', 'au', ' bad', '-i', 'ut', ' l', 'ju', '’', 'u', ' mai', 'ñ', '’', ' rab', 'u', ' se', ' lut', 'ut', ' st', 'iki', 'uang', ' rab', 'u'] ...`
- decoded: `kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …`

**GPT-4o / GPT-5.x (o200k_base)** — 41 tokens, round-trip ✅
- ids: `[74, 39613, 458, 13283, 12, 1027, 42191, 438, 11497, 1027, 1215, 1810, 17778, 458, 831, 297, 1838, 73, 753, 4790, 18499, 339, 305, 4734, 34085, 7412, 1871, 438, 428, 21721, 458, 41039, 339, 420, 5368, 60134, 428, 21721, 107275, 72] ...`
- tokens: `['k', 'upu', ' se', ' kad', '-', 'ep', ' bum', '’', 'ej', 'ep', ' x', 'ily', '’e', ' se', ' ma', ' n', 'ats', 'j', 'au', ' bad', '-i', 'ut', ' l', 'ju', '’u', ' mai', 'ñ', '’', ' r', 'abu', ' se', ' lut', 'ut', ' st', 'iki', 'uang', ' r', 'abu', ' lume', 'i'] ...`
- decoded: `kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …`

**Gemma 4** — 44 tokens, round-trip ✅
- ids: `[236767, 65017, 636, 14948, 236772, 838, 74464, 236858, 16308, 838, 1123, 1403, 236858, 236744, 636, 3504, 538, 2139, 236804, 826, 4287, 236772, 236747, 550, 537, 6686, 236858, 236756, 9122, 237168, 236858, 40581, 236756, 636, 42864, 550, 579, 5681, 44596, 40581] ...`
- tokens: `['k', 'upu', '▁se', '▁kad', '-', 'ep', '▁bum', '’', 'ej', 'ep', '▁x', 'ily', '’', 'e', '▁se', '▁ma', '▁n', 'ats', 'j', 'au', '▁bad', '-', 'i', 'ut', '▁l', 'ju', '’', 'u', '▁mai', 'ñ', '’', '▁rab', 'u', '▁se', '▁lut', 'ut', '▁st', 'iki', 'uang', '▁rab'] ...`
- decoded: `kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[87, 56442, 459, 11800, 104138, 121225, 524, 11254, 940, 831, 4434, 18094, 459, 2228, 307, 2574, 86, 1072, 7989, 18286, 318, 311, 6658, 56994, 5356, 2261, 524, 1288, 1800, 459, 33236, 318, 384, 5493, 34478, 1288, 1800, 72087, 85, 4410]`
- tokens: `['k', 'upu', 'Ġse', 'Ġkad', '-ep', 'Ġbum', 'âĢĻ', 'ej', 'ep', 'Ġx', 'ily', 'âĢĻe', 'Ġse', 'Ġma', 'Ġn', 'ats', 'j', 'au', 'Ġbad', '-i', 'ut', 'Ġl', 'ju', 'âĢĻu', 'Ġmai', 'Ã±', 'âĢĻ', 'Ġra', 'bu', 'Ġse', 'Ġlut', 'ut', 'Ġst', 'iki', 'uang', 'Ġra', 'bu', 'Ġlume', 'i', 'ĠâĢ¦']`
- decoded: `kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …`

**Mistral Large 3** — 37 tokens, round-trip ❌
- ids: `[106993, 1374, 2166, 1332, 1045, 2003, 1098, 3743, 1106, 2003, 1120, 4110, 1264, 19753, 2476, 2922, 1523, 1332, 18321, 1341, 1108, 5517, 1403, 2464, 1241, 5988, 116044, 1341, 1341, 1314, 1552, 5570, 1533, 5988, 1366, 3743, 1105]`
- tokens: `['kup', 'us', 'ek', 'ad', '-', 'ep', 'b', 'ume', 'j', 'ep', 'x', 'ily', 'es', 'eman', 'ats', 'ja', 'ub', 'ad', '-i', 'ut', 'l', 'ju', 'um', 'ai', 'ñ', 'rab', 'usel', 'ut', 'ut', 'st', 'ik', 'iu', 'ang', 'rab', 'ul', 'ume', 'i']`
- decoded: `kupusekad-epbumejepxilyesemanatsjaubad-iutljuumaiñrabuselututstikiuangrabulumei`

**Qwen3.8** — 42 tokens, round-trip ✅
- ids: `[74, 152655, 500, 65747, 12, 724, 70399, 515, 34295, 724, 830, 1487, 64515, 500, 7256, 307, 1798, 73, 2770, 3743, 17076, 330, 324, 8350, 515, 84, 16246, 5476, 515, 29575, 84, 500, 60707, 330, 352, 7330, 66289, 29575, 84, 164462] ...`
- tokens: `['k', 'upu', 'Ġse', 'Ġkad', '-', 'ep', 'Ġbum', 'âĢĻ', 'ej', 'ep', 'Ġx', 'ily', 'âĢĻe', 'Ġse', 'Ġma', 'Ġn', 'ats', 'j', 'au', 'Ġbad', '-i', 'ut', 'Ġl', 'ju', 'âĢĻ', 'u', 'Ġmai', 'Ã±', 'âĢĻ', 'Ġrab', 'u', 'Ġse', 'Ġlut', 'ut', 'Ġst', 'iki', 'uang', 'Ġrab', 'u', 'Ġlume'] ...`
- decoded: `kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …`

**DeepSeek-V4-Flash** — 43 tokens, round-trip ✅
- ids: `[77, 127806, 488, 59352, 97486, 125750, 442, 21946, 755, 1527, 1586, 442, 71, 488, 5164, 313, 2760, 76, 1751, 5763, 24207, 333, 314, 13326, 442, 87, 27608, 5119, 442, 1163, 14066, 488, 57716, 333, 370, 10234, 48687, 1163, 14066, 314] ...`
- tokens: `['k', 'upu', 'Ġse', 'Ġkad', '-ep', 'Ġbum', 'âĢĻ', 'ej', 'ep', 'Ġx', 'ily', 'âĢĻ', 'e', 'Ġse', 'Ġma', 'Ġn', 'ats', 'j', 'au', 'Ġbad', '-i', 'ut', 'Ġl', 'ju', 'âĢĻ', 'u', 'Ġmai', 'Ã±', 'âĢĻ', 'Ġra', 'bu', 'Ġse', 'Ġlut', 'ut', 'Ġst', 'iki', 'uang', 'Ġra', 'bu', 'Ġl'] ...`
- decoded: `kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …`

**GLM-5.2** — 42 tokens, round-trip ✅
- ids: `[137292, 84, 511, 67550, 12, 747, 72313, 527, 35292, 747, 856, 1541, 66284, 511, 7491, 308, 1862, 73, 2863, 3873, 17575, 332, 326, 8612, 527, 84, 16720, 5653, 527, 30454, 84, 511, 62381, 332, 357, 7570, 68111, 30454, 84, 150166] ...`
- tokens: `['kup', 'u', 'Ġse', 'Ġkad', '-', 'ep', 'Ġbum', 'âĢĻ', 'ej', 'ep', 'Ġx', 'ily', 'âĢĻe', 'Ġse', 'Ġma', 'Ġn', 'ats', 'j', 'au', 'Ġbad', '-i', 'ut', 'Ġl', 'ju', 'âĢĻ', 'u', 'Ġmai', 'Ã±', 'âĢĻ', 'Ġrab', 'u', 'Ġse', 'Ġlut', 'ut', 'Ġst', 'iki', 'uang', 'Ġrab', 'u', 'Ġlume'] ...`
- decoded: `kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …`

**Kimi K2.6** — 46 tokens, round-trip ✅
- ids: `[74, 771, 84, 647, 65233, 12, 1078, 291, 451, 553, 42006, 1078, 1288, 1985, 553, 68, 647, 14009, 326, 2632, 73, 1187, 6484, 31687, 358, 340, 20009, 553, 84, 40767, 13740, 553, 81410, 84, 647, 105928, 358, 400, 10719, 85849] ...`
- tokens: `['k', 'up', 'u', 'Ġse', 'Ġkad', '-', 'ep', 'Ġb', 'um', 'âĢĻ', 'ej', 'ep', 'Ġx', 'ily', 'âĢĻ', 'e', 'Ġse', 'Ġma', 'Ġn', 'ats', 'j', 'au', 'Ġbad', '-i', 'ut', 'Ġl', 'ju', 'âĢĻ', 'u', 'Ġmai', 'Ã±', 'âĢĻ', 'Ġrab', 'u', 'Ġse', 'Ġlut', 'ut', 'Ġst', 'iki', 'uang'] ...`
- decoded: `kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …`

**NLLB-200** — 38 tokens, round-trip ❌
- ids: `[32530, 130, 1422, 248105, 3774, 18920, 3, 127949, 248077, 397, 7037, 3, 248061, 130, 112, 201595, 33641, 6892, 248105, 248062, 105, 10971, 3, 248068, 1111, 248428, 3, 224434, 130, 12520, 105, 5300, 133680, 53, 224434, 98694, 248062, 622]`
- tokens: `['▁kupu', '▁se', '▁kad', '-', 'ep', '▁bum', '<unk>', 'eje', 'p', '▁x', 'ily', '<unk>', 'e', '▁se', '▁ma', '▁nats', 'jau', '▁bad', '-', 'i', 'ut', '▁lju', '<unk>', 'u', '▁mai', 'ñ', '<unk>', '▁rabu', '▁se', '▁lut', 'ut', '▁sti', 'kiu', 'ang', '▁rabu', '▁lume', 'i', '▁...']`
- decoded: `kupu se kad-ep bum<unk>ejep xily<unk>e se ma natsjau bad-iut lju<unk>u maiñ<unk> rabu se lutut stiki…`

**ByT5 (pure byte-level)** — 112 tokens, round-trip ✅
- ids: `[110, 120, 115, 120, 35, 118, 104, 35, 110, 100, 103, 48, 104, 115, 35, 101, 120, 112, 229, 131, 156, 104, 109, 104, 115, 35, 123, 108, 111, 124, 229, 131, 156, 104, 35, 118, 104, 35, 112, 100] ...`
- tokens: `['k', 'u', 'p', 'u', ' ', 's', 'e', ' ', 'k', 'a', 'd', '-', 'e', 'p', ' ', 'b', 'u', 'm', 'â', '\x80', '\x99', 'e', 'j', 'e', 'p', ' ', 'x', 'i', 'l', 'y', 'â', '\x80', '\x99', 'e', ' ', 's', 'e', ' ', 'm', 'a'] ...`
- decoded: `kupu se kad-ep bum’ejep xily’e se ma natsjau bad-iut lju’u maiñ’ rabu se lutut stikiuang rabu lumei …`

---
### ood — Oʼodham ha-ñeʼokĭ, Oʼodham ñiok

**Source text (first 100 chars):**
> Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…

**Tachiwin (ours)** — 34 tokens, round-trip ✅
- ids: `[2912, 970, 846, 1195, 838, 6327, 624, 931, 952, 3032, 3700, 971, 2085, 609, 666, 597, 846, 798, 54366, 4939, 735, 55484, 61148, 5587, 20649, 731, 32944, 14202, 756, 25966, 1281, 8456, 2280, 1506]`
- tokens: `['It', 'aĠch', 'ek', 'sh', 'aÃ±', 'Ġmet', 'Ġp', 'ich', 'uĠt', 'e-', 'pueb', 'roĠ', 'sit', 'Ġm', 'ur', 'Ġj', 'ek', 'ach', 'Ġkup', 'tar', 'ik', 'Ġjem', 'oĠpiĠ', 'unĠj', "a'ich", 'ok', 'Ġve', 'emet', 'aĠp', 'aĠmas', 'maĠ', 'mok', 'Ġji', 'âĢ¦']`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

**GPT-2** — 43 tokens, round-trip ✅
- ids: `[1026, 64, 1125, 591, 3099, 12654, 1138, 279, 488, 84, 573, 12, 79, 518, 7957, 1650, 4636, 474, 988, 620, 479, 37623, 283, 1134, 474, 41903, 31028, 555, 45091, 6, 488, 482, 1569, 368, 17167, 14187, 285, 11797, 285, 482] ...`
- tokens: `['It', 'a', 'Ġche', 'ks', 'ha', 'Ã±', 'Ġmet', 'Ġp', 'ich', 'u', 'Ġte', '-', 'p', 'ue', 'bro', 'Ġsit', 'Ġmur', 'Ġj', 'ek', 'ach', 'Ġk', 'upt', 'ar', 'ik', 'Ġj', 'emo', 'Ġpi', 'Ġun', 'Ġja', "'", 'ich', 'ok', 'Ġve', 'em', 'eta', 'Ġpa', 'Ġm', 'asma', 'Ġm', 'ok'] ...`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 41 tokens, round-trip ✅
- ids: `[2181, 64, 3091, 74, 15605, 5771, 2322, 281, 718, 84, 1028, 2320, 361, 15222, 2503, 8309, 503, 1247, 613, 597, 7717, 277, 1609, 503, 6868, 9115, 653, 12203, 6, 718, 564, 5320, 336, 1955, 7251, 9427, 1764, 296, 564, 74985] ...`
- tokens: `['It', 'a', ' che', 'k', 'sha', 'ñ', ' met', ' p', 'ich', 'u', ' te', '-p', 'ue', 'bro', ' sit', ' mur', ' j', 'ek', 'ach', ' k', 'upt', 'ar', 'ik', ' j', 'emo', ' pi', ' un', ' ja', "'", 'ich', 'ok', ' ve', 'em', 'eta', ' pa', ' mas', 'ma', ' m', 'ok', ' ji'] ...`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

**GPT-4o / GPT-5.x (o200k_base)** — 38 tokens, round-trip ✅
- ids: `[40, 1524, 169973, 1116, 9782, 1421, 275, 703, 84, 729, 3161, 466, 14996, 2353, 11426, 441, 886, 678, 2556, 555, 58089, 441, 7196, 6404, 537, 3165, 6, 703, 525, 1743, 347, 3589, 2428, 2948, 809, 36444, 24235, 1131]`
- tokens: `['I', 'ta', ' chek', 'sh', 'añ', ' met', ' p', 'ich', 'u', ' te', '-p', 'ue', 'bro', ' sit', ' mur', ' j', 'ek', 'ach', ' ku', 'pt', 'arik', ' j', 'emo', ' pi', ' un', ' ja', "'", 'ich', 'ok', ' ve', 'em', 'eta', ' pa', ' mas', 'ma', ' mok', ' ji', '…']`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[236777, 1246, 1273, 236767, 19547, 237168, 1645, 510, 734, 236756, 926, 236772, 236758, 687, 9372, 2178, 8962, 673, 1129, 813, 10115, 693, 44896, 673, 16294, 4604, 723, 4828, 236789, 734, 680, 1381, 581, 1766, 3306, 4397, 841, 61488, 21327, 237064]`
- tokens: `['I', 'ta', '▁che', 'k', 'sha', 'ñ', '▁met', '▁p', 'ich', 'u', '▁te', '-', 'p', 'ue', 'bro', '▁sit', '▁mur', '▁j', 'ek', 'ach', '▁ku', 'pt', 'arik', '▁j', 'emo', '▁pi', '▁un', '▁ja', "'", 'ich', 'ok', '▁ve', 'em', 'eta', '▁pa', '▁mas', 'ma', '▁mok', '▁ji', '…']`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

**Meta Muse Glimmer** — 39 tokens, round-trip ✅
- ids: `[53, 1237, 1258, 87, 1165, 10032, 1596, 276, 665, 97, 787, 2656, 458, 17509, 8905, 15384, 493, 971, 680, 383, 13729, 37518, 493, 8313, 4161, 445, 4088, 19, 665, 599, 1729, 347, 3270, 3091, 4877, 1252, 62875, 24438, 1456]`
- tokens: `['I', 'ta', 'Ġche', 'k', 'sh', 'aÃ±', 'Ġmet', 'Ġp', 'ich', 'u', 'Ġte', '-p', 'ue', 'bro', 'Ġsit', 'Ġmur', 'Ġj', 'ek', 'ach', 'Ġk', 'upt', 'arik', 'Ġj', 'emo', 'Ġpi', 'Ġun', 'Ġja', "'", 'ich', 'ok', 'Ġve', 'em', 'eta', 'Ġpa', 'Ġmas', 'ma', 'Ġmok', 'Ġji', 'âĢ¦']`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

**Mistral Large 3** — 34 tokens, round-trip ❌
- ids: `[2757, 4450, 1107, 42971, 1241, 4719, 1112, 1521, 2654, 4595, 20237, 2749, 1276, 92380, 20821, 1664, 4106, 1515, 73248, 14659, 112143, 1384, 2922, 1039, 1521, 1662, 1672, 43175, 1466, 1325, 20554, 1325, 1662, 5297]`
- tokens: `['It', 'ache', 'k', 'sha', 'ñ', 'met', 'p', 'ich', 'ute', '-p', 'ueb', 'ros', 'it', 'mur', 'jek', 'ach', 'ku', 'pt', 'arik', 'jem', 'opi', 'un', 'ja', "'", 'ich', 'ok', 've', 'emet', 'ap', 'am', 'asm', 'am', 'ok', 'ji']`
- decoded: `Itachekshañmetpichute-puebrositmurjekachkuptarikjemopiunja'ichokveemetapamasmamokji`

**Qwen3.8** — 39 tokens, round-trip ✅
- ids: `[2064, 64, 2920, 74, 14803, 5476, 2197, 280, 693, 84, 979, 2195, 356, 14447, 2364, 7889, 492, 1183, 595, 580, 7325, 153468, 492, 6515, 8668, 632, 11598, 6, 693, 547, 5043, 334, 1850, 6885, 8970, 1667, 181759, 71374, 1873]`
- tokens: `['It', 'a', 'Ġche', 'k', 'sha', 'Ã±', 'Ġmet', 'Ġp', 'ich', 'u', 'Ġte', '-p', 'ue', 'bro', 'Ġsit', 'Ġmur', 'Ġj', 'ek', 'ach', 'Ġk', 'upt', 'arik', 'Ġj', 'emo', 'Ġpi', 'Ġun', 'Ġja', "'", 'ich', 'ok', 'Ġve', 'em', 'eta', 'Ġpa', 'Ġmas', 'ma', 'Ġmok', 'Ġji', 'âĢ¦']`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

**DeepSeek-V4-Flash** — 40 tokens, round-trip ✅
- ids: `[2107, 67, 1639, 813, 4059, 5119, 1811, 280, 616, 87, 823, 3095, 614, 15077, 10434, 10288, 597, 1465, 756, 25079, 529, 64548, 597, 18872, 7323, 612, 9739, 9, 616, 633, 3125, 381, 5568, 2864, 7447, 2258, 292, 633, 33849, 1248]`
- tokens: `['It', 'a', 'Ġche', 'ks', 'ha', 'Ã±', 'Ġmet', 'Ġp', 'ich', 'u', 'Ġte', '-p', 'ue', 'bro', 'Ġsit', 'Ġmur', 'Ġj', 'ek', 'ach', 'Ġku', 'pt', 'arik', 'Ġj', 'emo', 'Ġpi', 'Ġun', 'Ġja', "'", 'ich', 'ok', 'Ġve', 'em', 'eta', 'Ġpa', 'Ġmas', 'ma', 'Ġm', 'ok', 'Ġji', 'âĢ¦']`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

**GLM-5.2** — 41 tokens, round-trip ✅
- ids: `[2132, 64, 3016, 74, 15235, 5653, 2270, 281, 713, 84, 1013, 2268, 361, 14866, 2444, 8145, 502, 1225, 610, 595, 7564, 277, 1579, 502, 6726, 8935, 650, 11931, 6, 713, 562, 5208, 336, 1915, 7106, 9240, 1728, 296, 562, 73311] ...`
- tokens: `['It', 'a', 'Ġche', 'k', 'sha', 'Ã±', 'Ġmet', 'Ġp', 'ich', 'u', 'Ġte', '-p', 'ue', 'bro', 'Ġsit', 'Ġmur', 'Ġj', 'ek', 'ach', 'Ġk', 'upt', 'ar', 'ik', 'Ġj', 'emo', 'Ġpi', 'Ġun', 'Ġja', "'", 'ich', 'ok', 'Ġve', 'em', 'eta', 'Ġpa', 'Ġmas', 'ma', 'Ġm', 'ok', 'Ġji'] ...`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

**Kimi K2.6** — 40 tokens, round-trip ✅
- ids: `[1744, 64, 3804, 74, 26500, 13740, 2998, 286, 969, 84, 1294, 3031, 434, 21626, 3658, 19277, 712, 1773, 959, 33843, 540, 287, 2046, 712, 14907, 21029, 1020, 17001, 6, 969, 687, 3042, 426, 5006, 13484, 18313, 2203, 153779, 61382, 4635]`
- tokens: `['It', 'a', 'Ġche', 'k', 'sha', 'Ã±', 'Ġmet', 'Ġp', 'ich', 'u', 'Ġte', '-p', 'ue', 'bro', 'Ġsit', 'Ġmur', 'Ġj', 'ek', 'ach', 'Ġku', 'pt', 'ar', 'ik', 'Ġj', 'emo', 'Ġpi', 'Ġun', 'Ġja', "'", 'ich', 'ok', 'Ġve', 'em', 'eta', 'Ġpa', 'Ġmas', 'ma', 'Ġmok', 'Ġji', 'âĢ¦']`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

**NLLB-200** — 37 tokens, round-trip ❌
- ids: `[18166, 228, 3010, 102, 248428, 1059, 780, 3469, 172, 248105, 1531, 515, 312, 2807, 5258, 61, 547, 65, 188499, 17571, 61, 2496, 780, 159, 423, 248116, 2892, 91, 440, 64, 778, 308, 756, 184, 3570, 850, 284]`
- tokens: `['▁Ita', '▁ch', 'eks', 'ha', 'ñ', '▁met', '▁pi', 'chu', '▁te', '-', 'pu', 'eb', 'ro', '▁sit', '▁mur', '▁j', 'eka', 'ch', '▁kupt', 'arik', '▁j', 'emo', '▁pi', '▁un', '▁ja', "'", 'ich', 'ok', '▁ve', 'em', 'eta', '▁pa', '▁mas', 'ma', '▁mok', '▁ji', '...']`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

**ByT5 (pure byte-level)** — 104 tokens, round-trip ✅
- ids: `[76, 119, 100, 35, 102, 107, 104, 110, 118, 107, 100, 198, 180, 35, 112, 104, 119, 35, 115, 108, 102, 107, 120, 35, 119, 104, 48, 115, 120, 104, 101, 117, 114, 35, 118, 108, 119, 35, 112, 120] ...`
- tokens: `['I', 't', 'a', ' ', 'c', 'h', 'e', 'k', 's', 'h', 'a', 'Ã', '±', ' ', 'm', 'e', 't', ' ', 'p', 'i', 'c', 'h', 'u', ' ', 't', 'e', '-', 'p', 'u', 'e', 'b', 'r', 'o', ' ', 's', 'i', 't', ' ', 'm', 'u'] ...`
- decoded: `Ita chekshañ met pichu te-puebro sit mur jekach kuptarik jemo pi un ja'ichok veemeta pa masma mok ji…`

---
### pia — Oob No'ok

**Source text (first 100 chars):**
> O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…

**Tachiwin (ours)** — 34 tokens, round-trip ✅
- ids: `[328, 7156, 782, 18816, 2423, 2806, 829, 6671, 4796, 12017, 704, 817, 24610, 1132, 10347, 1343, 314, 38878, 314, 673, 19145, 674, 1172, 816, 15561, 2083, 14663, 31126, 2189, 1659, 6143, 566, 730, 1506]`
- tokens: `['O', 'âĢĻon', 'aĠk', 'echiĠ', 'É¨x', 'gam', 'aĠy', 'aid', 'É¨r', 'iĠmat', 'im', 'aĠb', 'obo', 'iĠb', 'hÉ¨', 'naĠ', 'A', 'partadoĠ', 'A', 'Ġi', 'chiĠb', 'ax', 'eĠk', 'ech', 'iĠâĢĺ', 'É¨k', 'omaĠ', 'âĢĺÉ¨gaiĠ', 'lej', 'ixt', 'axi', 'on', 'aĠm', 'âĢ¦']`
- decoded: `O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…`

**GPT-2** — 55 tokens, round-trip ✅
- ids: `[46, 447, 247, 4450, 885, 11072, 220, 133, 101, 87, 70, 1689, 331, 1698, 133, 101, 380, 2603, 8083, 275, 20391, 72, 275, 71, 133, 101, 2616, 22596, 4533, 317, 220, 16590, 275, 38231, 885, 11072, 564, 246, 133, 101] ...`
- tokens: `['O', 'âĢ', 'Ļ', 'ona', 'Ġke', 'chi', 'Ġ', 'É', '¨', 'x', 'g', 'ama', 'Ġy', 'aid', 'É', '¨', 'ri', 'Ġmat', 'ima', 'Ġb', 'obo', 'i', 'Ġb', 'h', 'É', '¨', 'na', 'ĠApart', 'ado', 'ĠA', 'Ġ', 'ichi', 'Ġb', 'axe', 'Ġke', 'chi', 'ĠâĢ', 'ĺ', 'É', '¨'] ...`
- decoded: `O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 50 tokens, round-trip ✅
- ids: `[46, 529, 6863, 2004, 14946, 220, 133, 101, 87, 70, 3105, 379, 3864, 133, 101, 462, 5634, 7675, 36292, 6870, 44089, 133, 101, 3458, 35802, 2172, 362, 10864, 72, 293, 50839, 2004, 14946, 3451, 133, 101, 74, 7942, 3451, 133] ...`
- tokens: `['O', '’', 'ona', ' ke', 'chi', ' ', '�', '�', 'x', 'g', 'ama', ' y', 'aid', '�', '�', 'ri', ' mat', 'ima', ' bob', 'oi', ' bh', '�', '�', 'na', ' Apart', 'ado', ' A', ' ich', 'i', ' b', 'axe', ' ke', 'chi', ' ‘', '�', '�', 'k', 'oma', ' ‘', '�'] ...`
- decoded: `O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…`

**GPT-4o / GPT-5.x (o200k_base)** — 49 tokens, round-trip ✅
- ids: `[46, 438, 3180, 1610, 12172, 220, 133, 101, 87, 70, 2152, 2289, 315, 133, 101, 872, 2450, 3226, 27821, 3412, 11387, 133, 101, 1503, 33681, 1064, 355, 149550, 53282, 68, 1610, 12172, 2476, 133, 101, 74, 5534, 2476, 133, 101] ...`
- tokens: `['O', '’', 'ona', ' ke', 'chi', ' ', '�', '�', 'x', 'g', 'ama', ' ya', 'id', '�', '�', 'ri', ' mat', 'ima', ' bob', 'oi', ' bh', '�', '�', 'na', ' Apart', 'ado', ' A', ' ichi', ' bax', 'e', ' ke', 'chi', ' ‘', '�', '�', 'k', 'oma', ' ‘', '�', '�'] ...`
- decoded: `O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…`

**Gemma 4** — 44 tokens, round-trip ✅
- ids: `[236806, 236858, 4267, 1596, 6411, 236743, 247958, 15558, 2327, 4334, 547, 247958, 604, 1756, 3897, 34455, 5160, 14002, 247958, 1789, 25005, 1438, 562, 6838, 236747, 518, 55742, 1596, 6411, 2141, 247958, 236767, 5537, 2141, 247958, 236759, 1389, 674, 5573, 903] ...`
- tokens: `['O', '’', 'ona', '▁ke', 'chi', '▁', 'ɨ', 'xg', 'ama', '▁ya', 'id', 'ɨ', 'ri', '▁mat', 'ima', '▁bob', 'oi', '▁bh', 'ɨ', 'na', '▁Apart', 'ado', '▁A', '▁ich', 'i', '▁b', 'axe', '▁ke', 'chi', '▁‘', 'ɨ', 'k', 'oma', '▁‘', 'ɨ', 'g', 'ai', '▁le', 'ji', 'xt'] ...`
- decoded: `O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…`

**Meta Muse Glimmer** — 48 tokens, round-trip ✅
- ids: `[59, 524, 4536, 2110, 9342, 59828, 114, 176063, 2587, 4851, 321, 144, 114, 439, 2215, 3630, 46924, 5807, 29110, 144, 114, 1499, 58707, 1055, 352, 5780, 85, 297, 57292, 2110, 9342, 3187, 144, 114, 87, 6310, 3187, 144, 114, 83] ...`
- tokens: `['O', 'âĢĻ', 'ona', 'Ġke', 'chi', 'ĠÉ', '¨', 'xg', 'ama', 'Ġya', 'id', 'É', '¨', 'ri', 'Ġmat', 'ima', 'Ġbob', 'oi', 'Ġbh', 'É', '¨', 'na', 'ĠApart', 'ado', 'ĠA', 'Ġich', 'i', 'Ġb', 'axe', 'Ġke', 'chi', 'ĠâĢĺ', 'É', '¨', 'k', 'oma', 'ĠâĢĺ', 'É', '¨', 'g'] ...`
- decoded: `O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…`

**Mistral Large 3** — 32 tokens, round-trip ❌
- ids: `[1079, 1263, 2082, 1331, 2111, 1103, 1325, 8302, 1327, 10489, 94503, 1401, 35879, 1612, 1104, 2302, 107279, 2039, 1065, 1521, 1612, 38298, 1965, 1331, 108795, 9820, 1631, 5297, 1637, 2753, 1292, 1325]`
- tokens: `['O', 'on', 'ake', 'ch', 'ix', 'g', 'am', 'aya', 'id', 'rim', 'atim', 'ab', 'obo', 'ib', 'h', 'na', 'Apart', 'ado', 'A', 'ich', 'ib', 'axe', 'ke', 'ch', 'ikom', 'aga', 'ile', 'ji', 'xt', 'ax', 'ion', 'am']`
- decoded: `OonakechixgamayaidrimatimaboboibhnaApartadoAichibaxekechikomagailejixtaxionam`

**Qwen3.8** — 48 tokens, round-trip ✅
- ids: `[46, 515, 6510, 1895, 14183, 220, 133, 101, 87, 70, 2933, 374, 3651, 133, 101, 452, 5344, 7287, 34027, 6517, 41569, 133, 101, 3267, 33554, 2055, 357, 10323, 72, 292, 48066, 1895, 14183, 3260, 133, 101, 74, 7540, 3260, 133] ...`
- tokens: `['O', 'âĢĻ', 'ona', 'Ġke', 'chi', 'Ġ', 'É', '¨', 'x', 'g', 'ama', 'Ġy', 'aid', 'É', '¨', 'ri', 'Ġmat', 'ima', 'Ġbob', 'oi', 'Ġbh', 'É', '¨', 'na', 'ĠApart', 'ado', 'ĠA', 'Ġich', 'i', 'Ġb', 'axe', 'Ġke', 'chi', 'ĠâĢĺ', 'É', '¨', 'k', 'oma', 'ĠâĢĺ', 'É'] ...`
- decoded: `O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…`

**DeepSeek-V4-Flash** — 49 tokens, round-trip ✅
- ids: `[49, 442, 6880, 2124, 11540, 223, 136, 104, 111513, 4699, 13639, 329, 136, 104, 460, 1781, 8091, 59041, 8408, 83305, 136, 104, 2720, 42768, 2807, 334, 16363, 75, 291, 94350, 2124, 11540, 2096, 136, 104, 77, 6091, 2096, 136, 104] ...`
- tokens: `['O', 'âĢĻ', 'ona', 'Ġke', 'chi', 'Ġ', 'É', '¨', 'xg', 'ama', 'Ġya', 'id', 'É', '¨', 'ri', 'Ġmat', 'ima', 'Ġbob', 'oi', 'Ġbh', 'É', '¨', 'na', 'ĠApart', 'ado', 'ĠA', 'Ġich', 'i', 'Ġb', 'axe', 'Ġke', 'chi', 'ĠâĢĺ', 'É', '¨', 'k', 'oma', 'ĠâĢĺ', 'É', '¨'] ...`
- decoded: `O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…`

**GLM-5.2** — 45 tokens, round-trip ✅
- ids: `[46, 527, 6721, 1962, 14594, 220, 153839, 87, 70, 3029, 379, 3779, 153839, 461, 5517, 7523, 35018, 6728, 42744, 153839, 3376, 34531, 2123, 362, 10633, 72, 293, 49421, 1962, 14594, 3369, 153839, 74, 7786, 3369, 153839, 70, 2143, 512, 73] ...`
- tokens: `['O', 'âĢĻ', 'ona', 'Ġke', 'chi', 'Ġ', 'É¨', 'x', 'g', 'ama', 'Ġy', 'aid', 'É¨', 'ri', 'Ġmat', 'ima', 'Ġbob', 'oi', 'Ġbh', 'É¨', 'na', 'ĠApart', 'ado', 'ĠA', 'Ġich', 'i', 'Ġb', 'axe', 'Ġke', 'chi', 'ĠâĢĺ', 'É¨', 'k', 'oma', 'ĠâĢĺ', 'É¨', 'g', 'ai', 'Ġle', 'j'] ...`
- decoded: `O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…`

**Kimi K2.6** — 48 tokens, round-trip ✅
- ids: `[46, 553, 10991, 2591, 24671, 103607, 101, 86777, 6236, 364, 6001, 133, 101, 431, 3271, 13094, 53607, 12195, 57270, 133, 101, 4768, 41089, 5695, 401, 220, 62998, 291, 68032, 2591, 24671, 4286, 133, 101, 74, 11377, 4286, 133, 101, 70] ...`
- tokens: `['O', 'âĢĻ', 'ona', 'Ġke', 'chi', 'ĠÉ', '¨', 'xg', 'ama', 'Ġy', 'aid', 'É', '¨', 'ri', 'Ġmat', 'ima', 'Ġbob', 'oi', 'Ġbh', 'É', '¨', 'na', 'ĠApart', 'ado', 'ĠA', 'Ġ', 'ichi', 'Ġb', 'axe', 'Ġke', 'chi', 'ĠâĢĺ', 'É', '¨', 'k', 'oma', 'ĠâĢĺ', 'É', '¨', 'g'] ...`
- decoded: `O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…`

**NLLB-200** — 41 tokens, round-trip ❌
- ids: `[193, 3, 304, 244342, 248059, 251793, 248153, 97846, 160, 85, 251793, 174, 601, 653, 8684, 1220, 1391, 251793, 169, 121359, 1080, 70, 27960, 161, 3421, 244342, 248059, 3, 251793, 116765, 248059, 3, 251793, 2221, 96, 320, 55435, 1678, 304, 6] ...`
- tokens: `['▁O', '<unk>', 'ona', '▁kechi', '▁', 'ɨ', 'x', 'gama', '▁ya', 'id', 'ɨ', 'ri', '▁mat', 'ima', '▁bob', 'oi', '▁bh', 'ɨ', 'na', '▁Apart', 'ado', '▁A', '▁ichi', '▁ba', 'xe', '▁kechi', '▁', '<unk>', 'ɨ', 'koma', '▁', '<unk>', 'ɨ', 'gai', '▁le', 'ji', 'xta', 'xi', 'ona', '▁m'] ...`
- decoded: `O<unk>ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi <unk>ɨkoma <unk>ɨgai le…`

**ByT5 (pure byte-level)** — 114 tokens, round-trip ✅
- ids: `[82, 229, 131, 156, 114, 113, 100, 35, 110, 104, 102, 107, 108, 35, 204, 171, 123, 106, 100, 112, 100, 35, 124, 100, 108, 103, 204, 171, 117, 108, 35, 112, 100, 119, 108, 112, 100, 35, 101, 114] ...`
- tokens: `['O', 'â', '\x80', '\x99', 'o', 'n', 'a', ' ', 'k', 'e', 'c', 'h', 'i', ' ', 'É', '¨', 'x', 'g', 'a', 'm', 'a', ' ', 'y', 'a', 'i', 'd', 'É', '¨', 'r', 'i', ' ', 'm', 'a', 't', 'i', 'm', 'a', ' ', 'b', 'o'] ...`
- decoded: `O’ona kechi ɨxgama yaidɨri matima boboi bhɨna Apartado A ichi baxe kechi ‘ɨkoma ‘ɨgai lejixtaxiona m…`

---
### pls — Ngigua

**Source text (first 100 chars):**
> ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…

**Tachiwin (ours)** — 35 tokens, round-trip ✅
- ids: `[5784, 778, 28245, 2763, 606, 865, 1385, 1423, 583, 9982, 1688, 892, 979, 2233, 17852, 57827, 850, 1042, 1349, 369, 822, 583, 2427, 49059, 4330, 917, 12769, 3774, 9121, 583, 697, 750, 2826, 354, 1506]`
- tokens: `['ndu', 'de', 'eni,Ġ', 'ka', 'inĠ', 'th', 'iĠd', 'ink', 'un', 'xiĠn', 'ga', 'iĠj', 'ind', 'a,Ġn', 'unth', 'e,Ġku', 'Ġth', 'iĠx', 'ran', 'x', 'ra', 'un', 'xin', 'iĠka', 'inĠch', 'uj', 'niĠr', 'ajn', 'a.ĠK', 'un', 'ix', 'iĠt', 'een', 'i', 'âĢ¦']`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

**GPT-2** — 46 tokens, round-trip ✅
- ids: `[358, 2507, 43850, 11, 479, 391, 294, 72, 288, 676, 403, 29992, 23370, 1872, 474, 22261, 11, 48157, 1169, 11, 479, 84, 294, 72, 2124, 2596, 87, 430, 403, 87, 5362, 479, 391, 442, 23577, 8461, 374, 1228, 2616, 13] ...`
- tokens: `['nd', 'ude', 'eni', ',', 'Ġk', 'ain', 'Ġth', 'i', 'Ġd', 'ink', 'un', 'xi', 'Ġng', 'ai', 'Ġj', 'inda', ',', 'Ġnun', 'the', ',', 'Ġk', 'u', 'Ġth', 'i', 'Ġx', 'ran', 'x', 'ra', 'un', 'x', 'ini', 'Ġk', 'ain', 'Ġch', 'uj', 'ni', 'Ġr', 'aj', 'na', '.'] ...`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 42 tokens, round-trip ✅
- ids: `[303, 799, 34229, 11, 597, 467, 62428, 294, 771, 359, 11927, 7933, 2192, 503, 17872, 11, 29195, 1820, 11, 37700, 62428, 865, 6713, 87, 969, 359, 87, 6729, 597, 467, 523, 9832, 7907, 92528, 3458, 13, 43883, 953, 72, 9562] ...`
- tokens: `['nd', 'ude', 'eni', ',', ' k', 'ain', ' thi', ' d', 'ink', 'un', 'xi', ' ng', 'ai', ' j', 'inda', ',', ' nun', 'the', ',', ' ku', ' thi', ' x', 'ran', 'x', 'ra', 'un', 'x', 'ini', ' k', 'ain', ' ch', 'uj', 'ni', ' raj', 'na', '.', ' Kun', 'ix', 'i', ' teen'] ...`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

**GPT-4o / GPT-5.x (o200k_base)** — 38 tokens, round-trip ✅
- ids: `[301, 3525, 5572, 11, 122497, 14578, 167893, 373, 22180, 120416, 441, 7878, 11, 297, 2202, 273, 11, 2556, 14578, 1215, 8719, 87, 614, 373, 87, 2363, 122497, 549, 5848, 1906, 46358, 1503, 13, 43437, 73360, 729, 5572, 1131]`
- tokens: `['nd', 'ude', 'eni', ',', ' kain', ' thi', ' dink', 'un', 'xi', ' ngai', ' j', 'inda', ',', ' n', 'unt', 'he', ',', ' ku', ' thi', ' x', 'ran', 'x', 'ra', 'un', 'x', 'ini', ' kain', ' ch', 'uj', 'ni', ' raj', 'na', '.', ' Kun', 'ixi', ' te', 'eni', '…']`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

**Gemma 4** — 39 tokens, round-trip ✅
- ids: `[523, 2917, 9257, 236764, 133521, 11982, 513, 961, 602, 5119, 3375, 1389, 673, 11522, 236764, 18217, 1437, 236764, 10115, 11982, 1123, 5259, 236781, 601, 602, 236781, 2818, 133521, 677, 3751, 3598, 41495, 1789, 236761, 23045, 188257, 926, 9257, 237064]`
- tokens: `['nd', 'ude', 'eni', ',', '▁kain', '▁thi', '▁d', 'ink', 'un', 'xi', '▁ng', 'ai', '▁j', 'inda', ',', '▁nun', 'the', ',', '▁ku', '▁thi', '▁x', 'ran', 'x', 'ra', 'un', 'x', 'ini', '▁kain', '▁ch', 'uj', 'ni', '▁raj', 'na', '.', '▁Kun', 'ixi', '▁te', 'eni', '…']`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[90, 673, 454, 7602, 24, 103565, 16747, 269, 1007, 309, 16234, 1306, 1128, 493, 11274, 24, 15760, 2375, 24, 9170, 16747, 831, 4903, 100, 356, 309, 100, 2529, 103565, 522, 2987, 1690, 61877, 1499, 26, 49937, 169259, 787, 7602, 1456]`
- tokens: `['n', 'du', 'de', 'eni', ',', 'Ġkain', 'Ġthi', 'Ġd', 'ink', 'un', 'xi', 'Ġng', 'ai', 'Ġj', 'inda', ',', 'Ġnun', 'the', ',', 'Ġku', 'Ġthi', 'Ġx', 'ran', 'x', 'ra', 'un', 'x', 'ini', 'Ġkain', 'Ġch', 'uj', 'ni', 'Ġraj', 'na', '.', 'ĠKun', 'ixi', 'Ġte', 'eni', 'âĢ¦']`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

**Mistral Large 3** — 36 tokens, round-trip ❌
- ids: `[1298, 3794, 12215, 29874, 1493, 1411, 1327, 2077, 1384, 1120, 61158, 2043, 11785, 24996, 1384, 3265, 29874, 5130, 2111, 1931, 1120, 1357, 1384, 60292, 1552, 1493, 1331, 7657, 2729, 15932, 2302, 20231, 1384, 2111, 1752, 12215]`
- tokens: `['nd', 'ude', 'eni', ',k', 'ain', 'th', 'id', 'ink', 'un', 'x', 'inga', 'ij', 'inda', ',n', 'un', 'the', ',k', 'uth', 'ix', 'ran', 'x', 'ra', 'un', 'xin', 'ik', 'ain', 'ch', 'uj', 'ni', 'raj', 'na', '.K', 'un', 'ix', 'ite', 'eni']`
- decoded: `ndudeeni,kainthidinkunxingaijinda,nunthe,kuthixranxraunxinikainchujnirajna.Kunixiteeni`

**Qwen3.8** — 40 tokens, round-trip ✅
- ids: `[302, 768, 32029, 11, 189207, 59257, 293, 741, 354, 11329, 7531, 2075, 492, 16902, 11, 27184, 1719, 11, 35390, 59257, 830, 6368, 87, 926, 354, 87, 6383, 189207, 509, 9348, 7505, 88280, 3267, 13, 41368, 911, 72, 9099, 72, 1873]`
- tokens: `['nd', 'ude', 'eni', ',', 'Ġkain', 'Ġthi', 'Ġd', 'ink', 'un', 'xi', 'Ġng', 'ai', 'Ġj', 'inda', ',', 'Ġnun', 'the', ',', 'Ġku', 'Ġthi', 'Ġx', 'ran', 'x', 'ra', 'un', 'x', 'ini', 'Ġkain', 'Ġch', 'uj', 'ni', 'Ġraj', 'na', '.', 'ĠKun', 'ix', 'i', 'Ġteen', 'i', 'âĢ¦']`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

**DeepSeek-V4-Flash** — 40 tokens, round-trip ✅
- ids: `[289, 3685, 31374, 14, 34200, 56142, 283, 1143, 371, 8084, 16819, 2238, 597, 17320, 14, 32003, 1805, 14, 25079, 56142, 1527, 1619, 90, 337, 371, 90, 4981, 34200, 537, 4421, 5787, 106855, 2720, 16, 20991, 1423, 75, 18082, 75, 1248]`
- tokens: `['nd', 'ude', 'eni', ',', 'Ġkain', 'Ġthi', 'Ġd', 'ink', 'un', 'xi', 'Ġng', 'ai', 'Ġj', 'inda', ',', 'Ġnun', 'the', ',', 'Ġku', 'Ġthi', 'Ġx', 'ran', 'x', 'ra', 'un', 'x', 'ini', 'Ġkain', 'Ġch', 'uj', 'ni', 'Ġraj', 'na', '.', 'ĠKun', 'ix', 'i', 'Ġteen', 'i', 'âĢ¦']`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

**GLM-5.2** — 42 tokens, round-trip ✅
- ids: `[303, 793, 32969, 11, 595, 466, 60897, 294, 766, 359, 11659, 7777, 2143, 502, 17393, 11, 27998, 1782, 11, 36412, 60897, 856, 6576, 87, 956, 359, 87, 6591, 595, 466, 521, 9631, 7751, 90664, 3376, 13, 42539, 941, 72, 9374] ...`
- tokens: `['nd', 'ude', 'eni', ',', 'Ġk', 'ain', 'Ġthi', 'Ġd', 'ink', 'un', 'xi', 'Ġng', 'ai', 'Ġj', 'inda', ',', 'Ġnun', 'the', ',', 'Ġku', 'Ġthi', 'Ġx', 'ran', 'x', 'ra', 'un', 'x', 'ini', 'Ġk', 'ain', 'Ġch', 'uj', 'ni', 'Ġraj', 'na', '.', 'ĠKun', 'ix', 'i', 'Ġteen'] ...`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[299, 1300, 34505, 11, 718, 538, 332, 72, 304, 1096, 445, 12625, 14816, 3217, 712, 29424, 11, 78465, 2108, 11, 33843, 332, 72, 1288, 19610, 87, 1461, 445, 87, 6978, 718, 538, 650, 13453, 8746, 118539, 4768, 13, 49401, 117147] ...`
- tokens: `['nd', 'ude', 'eni', ',', 'Ġk', 'ain', 'Ġth', 'i', 'Ġd', 'ink', 'un', 'xi', 'Ġng', 'ai', 'Ġj', 'inda', ',', 'Ġnun', 'the', ',', 'Ġku', 'Ġth', 'i', 'Ġx', 'ran', 'x', 'ra', 'un', 'x', 'ini', 'Ġk', 'ain', 'Ġch', 'uj', 'ni', 'Ġraj', 'na', '.', 'ĠKun', 'ixi'] ...`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

**NLLB-200** — 36 tokens, round-trip ❌
- ids: `[490, 7406, 430, 248079, 23794, 3721, 45794, 24, 1678, 6073, 61, 2530, 248079, 237739, 110, 248079, 90, 3721, 397, 823, 248153, 92, 24, 248153, 294, 23794, 1514, 73231, 41906, 169, 248075, 217448, 1678, 172, 430, 284]`
- tokens: `['▁nd', 'ude', 'eni', ',', '▁kain', '▁thi', '▁dink', 'un', 'xi', '▁ngai', '▁j', 'inda', ',', '▁nunt', 'he', ',', '▁ku', '▁thi', '▁x', 'ran', 'x', 'ra', 'un', 'x', 'ini', '▁kain', '▁chu', 'jni', '▁raj', 'na', '.', '▁Kuni', 'xi', '▁te', 'eni', '...']`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[113, 103, 120, 103, 104, 104, 113, 108, 47, 35, 110, 100, 108, 113, 35, 119, 107, 108, 35, 103, 108, 113, 110, 120, 113, 123, 108, 35, 113, 106, 100, 108, 35, 109, 108, 113, 103, 100, 47, 35] ...`
- tokens: `['n', 'd', 'u', 'd', 'e', 'e', 'n', 'i', ',', ' ', 'k', 'a', 'i', 'n', ' ', 't', 'h', 'i', ' ', 'd', 'i', 'n', 'k', 'u', 'n', 'x', 'i', ' ', 'n', 'g', 'a', 'i', ' ', 'j', 'i', 'n', 'd', 'a', ',', ' '] ...`
- decoded: `ndudeeni, kain thi dinkunxi ngai jinda, nunthe, ku thi xranxraunxini kain chujni rajna. Kunixi teeni…`

---
### poi — Nuntajɨ̱yi

**Source text (first 100 chars):**
> Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…

**Tachiwin (ours)** — 38 tokens, round-trip ✅
- ids: `[47359, 40547, 577, 882, 1320, 17600, 23457, 368, 14844, 1643, 651, 1320, 28908, 9287, 3303, 616, 1138, 945, 938, 898, 16175, 1856, 1585, 577, 361, 59265, 846, 719, 3296, 542, 1711, 35556, 14844, 1643, 882, 359, 6775, 1506]`
- tokens: `['JeâĢĻm', 'ĠwÉ¨É¨', 'âĢĻ', 'ang', 'mat', 'nen', 'É¨É¨m', 'w', 'É¨âĢĻÉ¨', 'pĠ', 'ing', 'mat', 'paâĢĻap', 'ĠjeâĢĻm', 'Ġja', 'ak', 'aĠw', 'iÃ±', 'ty', 'ip', 'É¨kĠ', 'ityĠ', 'yÉ¨', 'âĢĻ', 'p', 'ĠweâĢĻ', 'ek', 'ij', 'oom', ',Ġ', 'ity', 'yajw', 'É¨âĢĻÉ¨', 'pĠ', 'ang', 'n', 'asm', 'âĢ¦']`
- decoded: `Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…`

**GPT-2** — 76 tokens, round-trip ✅
- ids: `[40932, 447, 247, 76, 266, 133, 101, 133, 101, 447, 247, 648, 6759, 38572, 133, 101, 133, 101, 76, 86, 133, 101, 447, 247, 133, 101, 79, 5347, 6759, 8957, 447, 247, 499, 11223, 447, 247, 76, 45091, 8130, 45967] ...`
- tokens: `['Je', 'âĢ', 'Ļ', 'm', 'Ġw', 'É', '¨', 'É', '¨', 'âĢ', 'Ļ', 'ang', 'mat', 'nen', 'É', '¨', 'É', '¨', 'm', 'w', 'É', '¨', 'âĢ', 'Ļ', 'É', '¨', 'p', 'Ġing', 'mat', 'pa', 'âĢ', 'Ļ', 'ap', 'Ġje', 'âĢ', 'Ļ', 'm', 'Ġja', 'aka', 'Ġwi'] ...`
- decoded: `Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 65 tokens, round-trip ✅
- ids: `[30854, 4344, 289, 133, 101, 133, 101, 529, 526, 8637, 12778, 133, 101, 133, 101, 45228, 133, 101, 529, 133, 101, 79, 6892, 8637, 6733, 529, 391, 4864, 4344, 12203, 13637, 24129, 5771, 1919, 575, 133, 101, 74, 433, 88] ...`
- tokens: `['Je', '’m', ' w', '�', '�', '�', '�', '’', 'ang', 'mat', 'nen', '�', '�', '�', '�', 'mw', '�', '�', '’', '�', '�', 'p', ' ing', 'mat', 'pa', '’', 'ap', ' je', '’m', ' ja', 'aka', ' wi', 'ñ', 'ty', 'ip', '�', '�', 'k', ' it', 'y'] ...`
- decoded: `Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…`

**GPT-4o / GPT-5.x (o200k_base)** — 61 tokens, round-trip ✅
- ids: `[11302, 4572, 286, 133, 101, 133, 101, 438, 516, 8872, 2542, 133, 101, 133, 101, 67625, 133, 101, 438, 133, 101, 79, 4012, 8872, 3899, 30269, 1264, 4572, 115485, 20219, 1871, 1206, 488, 133, 101, 74, 68139, 342, 133, 101] ...`
- tokens: `['Je', '’m', ' w', '�', '�', '�', '�', '’', 'ang', 'mat', 'nen', '�', '�', '�', '�', 'mw', '�', '�', '’', '�', '�', 'p', ' ing', 'mat', 'pa', '’ap', ' je', '’m', ' jaaka', ' wi', 'ñ', 'ty', 'ip', '�', '�', 'k', ' ity', ' y', '�', '�'] ...`
- decoded: `Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…`

**Gemma 4** — 56 tokens, round-trip ✅
- ids: `[18109, 236858, 236757, 515, 247958, 247958, 236858, 698, 2956, 5516, 247958, 247958, 64342, 247958, 236858, 247958, 236758, 4616, 2956, 4423, 236858, 670, 2185, 236858, 236757, 4828, 6238, 18780, 237168, 1363, 760, 247958, 236767, 149101, 570, 247958, 236858, 236758, 692, 236858] ...`
- tokens: `['Je', '’', 'm', '▁w', 'ɨ', 'ɨ', '’', 'ang', 'mat', 'nen', 'ɨ', 'ɨ', 'mw', 'ɨ', '’', 'ɨ', 'p', '▁ing', 'mat', 'pa', '’', 'ap', '▁je', '’', 'm', '▁ja', 'aka', '▁wi', 'ñ', 'ty', 'ip', 'ɨ', 'k', '▁ity', '▁y', 'ɨ', '’', 'p', '▁we', '’'] ...`
- decoded: `Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…`

**Meta Muse Glimmer** — 63 tokens, round-trip ✅
- ids: `[13856, 9451, 306, 144, 114, 144, 114, 524, 482, 3031, 3459, 144, 114, 144, 114, 58163, 144, 114, 524, 144, 114, 92, 5429, 3031, 4467, 29563, 1997, 9451, 4088, 8187, 49793, 2261, 1178, 607, 144, 114, 87, 119841, 386, 144] ...`
- tokens: `['Je', 'âĢĻm', 'Ġw', 'É', '¨', 'É', '¨', 'âĢĻ', 'ang', 'mat', 'nen', 'É', '¨', 'É', '¨', 'mw', 'É', '¨', 'âĢĻ', 'É', '¨', 'p', 'Ġing', 'mat', 'pa', 'âĢĻap', 'Ġje', 'âĢĻm', 'Ġja', 'aka', 'Ġwi', 'Ã±', 'ty', 'ip', 'É', '¨', 'k', 'Ġity', 'Ġy', 'É'] ...`
- decoded: `Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…`

**Mistral Large 3** — 32 tokens, round-trip ❌
- ids: `[1074, 1356, 74503, 7238, 5364, 1109, 1119, 10577, 7238, 5142, 1466, 14659, 2922, 1489, 45809, 1241, 2760, 1586, 1107, 1532, 2493, 22187, 13822, 1313, 1044, 1532, 1121, 2146, 35479, 1533, 17351, 1109]`
- tokens: `['J', 'em', 'wang', 'mat', 'nen', 'm', 'w', 'ping', 'mat', 'pa', 'ap', 'jem', 'ja', 'ak', 'awi', 'ñ', 'ty', 'ip', 'k', 'ity', 'yp', 'week', 'ijo', 'om', ',', 'ity', 'y', 'aj', 'wp', 'ang', 'nas', 'm']`
- decoded: `Jemwangmatnenmwpingmatpaapjemjaakawiñtyipkityypweekijoom,ityyajwpangnasm`

**Qwen3.8** — 65 tokens, round-trip ✅
- ids: `[28783, 4110, 288, 133, 101, 133, 101, 515, 512, 8210, 12137, 133, 101, 133, 101, 42662, 133, 101, 515, 133, 101, 79, 6537, 8210, 6387, 515, 385, 4606, 4110, 11598, 12949, 22526, 5476, 1816, 558, 133, 101, 74, 424, 88] ...`
- tokens: `['Je', 'âĢĻm', 'Ġw', 'É', '¨', 'É', '¨', 'âĢĻ', 'ang', 'mat', 'nen', 'É', '¨', 'É', '¨', 'mw', 'É', '¨', 'âĢĻ', 'É', '¨', 'p', 'Ġing', 'mat', 'pa', 'âĢĻ', 'ap', 'Ġje', 'âĢĻm', 'Ġja', 'aka', 'Ġwi', 'Ã±', 'ty', 'ip', 'É', '¨', 'k', 'Ġit', 'y'] ...`
- decoded: `Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…`

**DeepSeek-V4-Flash** — 66 tokens, round-trip ✅
- ids: `[24340, 442, 79, 281, 136, 104, 136, 104, 442, 555, 6424, 10026, 136, 104, 136, 104, 107366, 136, 104, 442, 136, 104, 82, 6866, 6424, 6256, 442, 630, 3891, 442, 79, 9739, 10118, 76959, 5119, 1189, 632, 136, 104, 77] ...`
- tokens: `['Je', 'âĢĻ', 'm', 'Ġw', 'É', '¨', 'É', '¨', 'âĢĻ', 'ang', 'mat', 'nen', 'É', '¨', 'É', '¨', 'mw', 'É', '¨', 'âĢĻ', 'É', '¨', 'p', 'Ġing', 'mat', 'pa', 'âĢĻ', 'ap', 'Ġje', 'âĢĻ', 'm', 'Ġja', 'aka', 'Ġwi', 'Ã±', 'ty', 'ip', 'É', '¨', 'k'] ...`
- decoded: `Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…`

**GLM-5.2** — 55 tokens, round-trip ✅
- ids: `[29640, 4249, 289, 153839, 153839, 527, 524, 8469, 12489, 153839, 153839, 43873, 153839, 527, 153839, 79, 6749, 8469, 6595, 527, 391, 4759, 4249, 11931, 13326, 23187, 5653, 1881, 573, 153839, 74, 432, 88, 379, 153839, 527, 79, 582, 527, 1225] ...`
- tokens: `['Je', 'âĢĻm', 'Ġw', 'É¨', 'É¨', 'âĢĻ', 'ang', 'mat', 'nen', 'É¨', 'É¨', 'mw', 'É¨', 'âĢĻ', 'É¨', 'p', 'Ġing', 'mat', 'pa', 'âĢĻ', 'ap', 'Ġje', 'âĢĻm', 'Ġja', 'aka', 'Ġwi', 'Ã±', 'ty', 'ip', 'É¨', 'k', 'Ġit', 'y', 'Ġy', 'É¨', 'âĢĻ', 'p', 'Ġwe', 'âĢĻ', 'ek'] ...`
- decoded: `Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…`

**Kimi K2.6** — 65 tokens, round-trip ✅
- ids: `[80792, 4936, 284, 133, 101, 133, 101, 553, 678, 9894, 64861, 133, 101, 133, 101, 37447, 133, 101, 553, 133, 101, 79, 8908, 9894, 10679, 553, 447, 9361, 4936, 17001, 16528, 54146, 13740, 1276, 699, 133, 101, 74, 483, 88] ...`
- tokens: `['Je', 'âĢĻm', 'Ġw', 'É', '¨', 'É', '¨', 'âĢĻ', 'ang', 'mat', 'nen', 'É', '¨', 'É', '¨', 'mw', 'É', '¨', 'âĢĻ', 'É', '¨', 'p', 'Ġing', 'mat', 'pa', 'âĢĻ', 'ap', 'Ġje', 'âĢĻm', 'Ġja', 'aka', 'Ġwi', 'Ã±', 'ty', 'ip', 'É', '¨', 'k', 'Ġit', 'y'] ...`
- decoded: `Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…`

**NLLB-200** — 53 tokens, round-trip ❌
- ids: `[1048, 3, 248070, 40, 251793, 251793, 3, 53, 2853, 2416, 251793, 251793, 72430, 251793, 3, 251793, 248077, 1405, 2853, 273, 3, 151, 303, 3, 248070, 22725, 51958, 248065, 80047, 251793, 248071, 14546, 35, 251793, 3, 248077, 659, 3, 2615, 638] ...`
- tokens: `['▁Je', '<unk>', 'm', '▁w', 'ɨ', 'ɨ', '<unk>', 'ang', 'mat', 'nen', 'ɨ', 'ɨ', 'mw', 'ɨ', '<unk>', 'ɨ', 'p', '▁ing', 'mat', 'pa', '<unk>', 'ap', '▁je', '<unk>', 'm', '▁jaaka', '▁wiñ', 't', 'yip', 'ɨ', 'k', '▁ity', '▁y', 'ɨ', '<unk>', 'p', '▁we', '<unk>', 'eki', 'jo'] ...`
- decoded: `Je<unk>m wɨɨ<unk>angmatnenɨɨmwɨ<unk>ɨp ingmatpa<unk>ap je<unk>m jaaka wiñtyipɨk ity yɨ<unk>p we<unk>…`

**ByT5 (pure byte-level)** — 130 tokens, round-trip ✅
- ids: `[77, 104, 229, 131, 156, 112, 35, 122, 204, 171, 204, 171, 229, 131, 156, 100, 113, 106, 112, 100, 119, 113, 104, 113, 204, 171, 204, 171, 112, 122, 204, 171, 229, 131, 156, 204, 171, 115, 35, 108] ...`
- tokens: `['J', 'e', 'â', '\x80', '\x99', 'm', ' ', 'w', 'É', '¨', 'É', '¨', 'â', '\x80', '\x99', 'a', 'n', 'g', 'm', 'a', 't', 'n', 'e', 'n', 'É', '¨', 'É', '¨', 'm', 'w', 'É', '¨', 'â', '\x80', '\x99', 'É', '¨', 'p', ' ', 'i'] ...`
- decoded: `Je’m wɨɨ’angmatnenɨɨmwɨ’ɨp ingmatpa’ap je’m jaaka wiñtyipɨk ity yɨ’p we’ekijoom, ityyajwɨ’ɨp angnasm…`

---
### knj — K'anjob'al

**Source text (first 100 chars):**
> XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…

**Tachiwin (ours)** — 38 tokens, round-trip ✅
- ids: `[337, 1524, 559, 330, 5273, 647, 6973, 577, 18870, 731, 23753, 3052, 618, 3540, 1900, 3998, 548, 4142, 23748, 552, 2288, 7485, 744, 1923, 674, 6009, 647, 4240, 647, 29698, 19820, 1049, 6973, 1092, 685, 2671, 734, 1506]`
- tokens: `['X', 'II', '.Ġ', 'Q', 'âĢĻan', 'onĠ', 'heb', 'âĢĻ', 'Ġsy', 'ok', 'obâĢĻ', 'alĠy', 'et', 'ĠchiĠ', 'wat', 'xj', 'iĠ', 'ajĠs', 'qâĢĻ', 'in', 'alĠs', 'kon', 'ob', 'âĢĻĠ', 'ax', 'kaĠt', 'onĠ', 'yal', 'onĠ', 'tzet', 'Ġkaj', 'ayĠ', 'heb', ',Ġm', 'ul', 'naj', 'Ġh', 'âĢ¦']`
- decoded: `XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…`

**GPT-2** — 52 tokens, round-trip ✅
- ids: `[55, 3978, 13, 1195, 447, 247, 36902, 339, 65, 447, 247, 827, 482, 672, 447, 247, 282, 1865, 33166, 4383, 87, 7285, 257, 73, 19862, 447, 247, 1292, 1341, 261, 672, 447, 247, 7877, 4914, 5680, 331, 40755, 256, 89] ...`
- tokens: `['X', 'II', '.', 'ĠQ', 'âĢ', 'Ļ', 'anon', 'Ġhe', 'b', 'âĢ', 'Ļ', 'Ġsy', 'ok', 'ob', 'âĢ', 'Ļ', 'al', 'Ġyet', 'Ġchi', 'Ġwat', 'x', 'ji', 'Ġa', 'j', 'Ġsq', 'âĢ', 'Ļ', 'inal', 'Ġsk', 'on', 'ob', 'âĢ', 'Ļ', 'Ġax', 'ka', 'Ġton', 'Ġy', 'alon', 'Ġt', 'z'] ...`
- decoded: `XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 43 tokens, round-trip ✅
- ids: `[55, 5660, 13, 1229, 529, 60010, 59241, 529, 6705, 564, 677, 529, 278, 3686, 26883, 30125, 87, 7910, 26514, 18522, 529, 992, 1940, 263, 677, 529, 3944, 4657, 8941, 379, 44711, 43628, 295, 597, 1662, 352, 59241, 11, 15975, 77] ...`
- tokens: `['X', 'II', '.', ' Q', '’', 'anon', ' heb', '’', ' sy', 'ok', 'ob', '’', 'al', ' yet', ' chi', ' wat', 'x', 'ji', ' aj', ' sq', '’', 'inal', ' sk', 'on', 'ob', '’', ' ax', 'ka', ' ton', ' y', 'alon', ' tz', 'et', ' k', 'aj', 'ay', ' heb', ',', ' mul', 'n'] ...`
- decoded: `XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…`

**GPT-4o / GPT-5.x (o200k_base)** — 39 tokens, round-trip ✅
- ids: `[55, 6013, 13, 1486, 33653, 263, 5021, 438, 6157, 525, 630, 45224, 5073, 13069, 4737, 87, 4133, 7261, 24743, 438, 1028, 167722, 630, 438, 6807, 1854, 8349, 342, 54452, 260, 16049, 15156, 356, 5021, 11, 9975, 161667, 312, 1131]`
- tokens: `['X', 'II', '.', ' Q', '’an', 'on', ' heb', '’', ' sy', 'ok', 'ob', '’al', ' yet', ' chi', ' wat', 'x', 'ji', ' aj', ' sq', '’', 'inal', ' skon', 'ob', '’', ' ax', 'ka', ' ton', ' y', 'alon', ' t', 'zet', ' kaj', 'ay', ' heb', ',', ' mul', 'naj', ' h', '…']`
- decoded: `XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…`

**Gemma 4** — 39 tokens, round-trip ✅
- ids: `[142376, 236761, 1366, 236858, 33425, 19528, 236858, 4587, 680, 982, 236858, 514, 3819, 8665, 6696, 236781, 5573, 10377, 18288, 236858, 1049, 146852, 982, 236858, 4385, 2339, 7998, 570, 41004, 494, 23787, 31986, 571, 19528, 236764, 13430, 122093, 534, 237064]`
- tokens: `['XII', '.', '▁Q', '’', 'anon', '▁heb', '’', '▁sy', 'ok', 'ob', '’', 'al', '▁yet', '▁chi', '▁wat', 'x', 'ji', '▁aj', '▁sq', '’', 'inal', '▁skon', 'ob', '’', '▁ax', 'ka', '▁ton', '▁y', 'alon', '▁t', 'zet', '▁kaj', 'ay', '▁heb', ',', '▁mul', 'naj', '▁h', '…']`
- decoded: `XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…`

**Meta Muse Glimmer** — 38 tokens, round-trip ✅
- ids: `[196315, 26, 1902, 524, 47455, 15272, 524, 10342, 599, 619, 39523, 7441, 9552, 10525, 100, 3600, 8396, 28817, 524, 1041, 91401, 619, 524, 4810, 1817, 9782, 386, 48458, 260, 15092, 35087, 409, 15272, 24, 10993, 108733, 327, 1456]`
- tokens: `['XII', '.', 'ĠQ', 'âĢĻ', 'anon', 'Ġheb', 'âĢĻ', 'Ġsy', 'ok', 'ob', 'âĢĻal', 'Ġyet', 'Ġchi', 'Ġwat', 'x', 'ji', 'Ġaj', 'Ġsq', 'âĢĻ', 'inal', 'Ġskon', 'ob', 'âĢĻ', 'Ġax', 'ka', 'Ġton', 'Ġy', 'alon', 'Ġt', 'zet', 'Ġkaj', 'ay', 'Ġheb', ',', 'Ġmul', 'naj', 'Ġh', 'âĢ¦']`
- decoded: `XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…`

**Mistral Large 3** — 33 tokens, round-trip ❌
- ids: `[128854, 33169, 31633, 1268, 5136, 1121, 1662, 5156, 48560, 7704, 74361, 1120, 1106, 1485, 6519, 1113, 1912, 2728, 1263, 1724, 2753, 15609, 4919, 1279, 1697, 10337, 79036, 1417, 42350, 38666, 1366, 117167, 1104]`
- tokens: `['XII', '.Q', 'anon', 'he', 'bs', 'y', 'ok', 'obal', 'yet', 'chi', 'wat', 'x', 'j', 'ia', 'js', 'q', 'inal', 'sk', 'on', 'ob', 'ax', 'kat', 'ony', 'al', 'ont', 'zet', 'kaj', 'ay', 'heb', ',m', 'ul', 'naj', 'h']`
- decoded: `XII.Qanonhebsyokobalyetchiwatxjiajsqinalskonobaxkatonyalontzetkajayheb,mulnajh`

**Qwen3.8** — 40 tokens, round-trip ✅
- ids: `[55, 5370, 13, 1167, 515, 56917, 56189, 515, 6361, 547, 656, 515, 278, 3482, 24977, 28078, 87, 7508, 24632, 17492, 515, 946, 196679, 656, 515, 3731, 4405, 8501, 374, 42167, 41114, 294, 164149, 347, 56189, 11, 15144, 187725, 304, 1873]`
- tokens: `['X', 'II', '.', 'ĠQ', 'âĢĻ', 'anon', 'Ġheb', 'âĢĻ', 'Ġsy', 'ok', 'ob', 'âĢĻ', 'al', 'Ġyet', 'Ġchi', 'Ġwat', 'x', 'ji', 'Ġaj', 'Ġsq', 'âĢĻ', 'inal', 'Ġskon', 'ob', 'âĢĻ', 'Ġax', 'ka', 'Ġton', 'Ġy', 'alon', 'Ġtz', 'et', 'Ġkaj', 'ay', 'Ġheb', ',', 'Ġmul', 'naj', 'Ġh', 'âĢ¦']`
- decoded: `XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…`

**DeepSeek-V4-Flash** — 42 tokens, round-trip ✅
- ids: `[58, 3432, 16, 1646, 442, 33100, 67989, 442, 4615, 633, 924, 442, 282, 4671, 23442, 7880, 90, 7063, 35255, 30007, 442, 1534, 1881, 265, 924, 442, 6553, 3332, 9978, 383, 55619, 259, 26008, 50178, 386, 67989, 14, 21740, 80, 1587] ...`
- tokens: `['X', 'II', '.', 'ĠQ', 'âĢĻ', 'anon', 'Ġheb', 'âĢĻ', 'Ġsy', 'ok', 'ob', 'âĢĻ', 'al', 'Ġyet', 'Ġchi', 'Ġwat', 'x', 'ji', 'Ġaj', 'Ġsq', 'âĢĻ', 'inal', 'Ġsk', 'on', 'ob', 'âĢĻ', 'Ġax', 'ka', 'Ġton', 'Ġy', 'alon', 'Ġt', 'zet', 'Ġkaj', 'ay', 'Ġheb', ',', 'Ġmul', 'n', 'aj'] ...`
- decoded: `XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…`

**GLM-5.2** — 42 tokens, round-trip ✅
- ids: `[55, 5543, 13, 1207, 527, 58503, 57745, 527, 6568, 562, 674, 527, 278, 3602, 25718, 28920, 87, 7754, 25359, 18003, 527, 977, 1901, 263, 674, 527, 3859, 4554, 8765, 379, 43361, 42284, 295, 595, 1630, 352, 57745, 11, 15590, 149929] ...`
- tokens: `['X', 'II', '.', 'ĠQ', 'âĢĻ', 'anon', 'Ġheb', 'âĢĻ', 'Ġsy', 'ok', 'ob', 'âĢĻ', 'al', 'Ġyet', 'Ġchi', 'Ġwat', 'x', 'ji', 'Ġaj', 'Ġsq', 'âĢĻ', 'inal', 'Ġsk', 'on', 'ob', 'âĢĻ', 'Ġax', 'ka', 'Ġton', 'Ġy', 'alon', 'Ġtz', 'et', 'Ġk', 'aj', 'ay', 'Ġheb', ',', 'Ġmul', 'naj'] ...`
- decoded: `XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…`

**Kimi K2.6** — 44 tokens, round-trip ✅
- ids: `[55, 8104, 13, 1999, 553, 53856, 644, 65, 553, 14135, 687, 1031, 553, 283, 5412, 56071, 13527, 87, 15799, 32475, 27207, 553, 1483, 2468, 263, 1031, 553, 8631, 6296, 13722, 364, 66975, 55124, 305, 53612, 385, 644, 65, 11, 18200] ...`
- tokens: `['X', 'II', '.', 'ĠQ', 'âĢĻ', 'anon', 'Ġhe', 'b', 'âĢĻ', 'Ġsy', 'ok', 'ob', 'âĢĻ', 'al', 'Ġyet', 'Ġchi', 'Ġwat', 'x', 'ji', 'Ġaj', 'Ġsq', 'âĢĻ', 'inal', 'Ġsk', 'on', 'ob', 'âĢĻ', 'Ġax', 'ka', 'Ġton', 'Ġy', 'alon', 'Ġtz', 'et', 'Ġkaj', 'ay', 'Ġhe', 'b', ',', 'Ġmul'] ...`
- decoded: `XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…`

**NLLB-200** — 38 tokens, round-trip ❌
- ids: `[101820, 248075, 967, 3, 38335, 4698, 3, 1265, 63915, 3, 41, 5563, 1001, 1433, 248153, 320, 2612, 177083, 3, 15481, 52733, 267, 3, 9367, 162, 7016, 9258, 18, 7, 5170, 3021, 88, 4698, 248079, 3948, 112468, 28, 284]`
- tokens: `['▁XII', '.', '▁Q', '<unk>', 'anon', '▁heb', '<unk>', '▁sy', 'okob', '<unk>', 'al', '▁yet', '▁chi', '▁wat', 'x', 'ji', '▁aj', '▁sq', '<unk>', 'inal', '▁skon', 'ob', '<unk>', '▁ax', 'ka', '▁ton', '▁yal', 'on', '▁t', 'zet', '▁kaj', 'ay', '▁heb', ',', '▁mul', 'naj', '▁h', '...']`
- decoded: `XII. Q<unk>anon heb<unk> syokob<unk>al yet chi watxji aj sq<unk>inal skonob<unk> axka ton yalon tzet…`

**ByT5 (pure byte-level)** — 113 tokens, round-trip ✅
- ids: `[91, 76, 76, 49, 35, 84, 229, 131, 156, 100, 113, 114, 113, 35, 107, 104, 101, 229, 131, 156, 35, 118, 124, 114, 110, 114, 101, 229, 131, 156, 100, 111, 35, 124, 104, 119, 35, 102, 107, 108] ...`
- tokens: `['X', 'I', 'I', '.', ' ', 'Q', 'â', '\x80', '\x99', 'a', 'n', 'o', 'n', ' ', 'h', 'e', 'b', 'â', '\x80', '\x99', ' ', 's', 'y', 'o', 'k', 'o', 'b', 'â', '\x80', '\x99', 'a', 'l', ' ', 'y', 'e', 't', ' ', 'c', 'h', 'i'] ...`
- decoded: `XII. Q’anon heb’ syokob’al yet chi watxji aj sq’inal skonob’ axka ton yalon tzet kajay heb, mulnaj h…`

---
### mhc — Mocho'

**Source text (first 100 chars):**
> CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…

**Tachiwin (ours)** — 36 tokens, round-trip ✅
- ids: `[4187, 334, 2598, 318, 3804, 18899, 2137, 20727, 9973, 19994, 30238, 14970, 811, 33077, 729, 735, 50043, 599, 1596, 2183, 14638, 356, 1033, 1042, 37037, 1743, 20484, 1141, 732, 728, 1705, 566, 1292, 1282, 5475, 1506]`
- tokens: `['CH', 'U', 'ĠK', 'E', 'ĠX', "K'", 'UL', 'AĠT', 'iĠteĠ', 'prop', 'west', 'aĠmet', 'od', 'olo', 'oj', 'ik', 'aĠchuĠ', 'aj', 'lin', 'iĠw', 'eĠloĠ', 'k', 'eĠj', 'iĠx', "k'u", 'lanĠ', 'suj', 'eri', 'ir', 'Ġw', 'eĠch', 'on', 'lenĠ', "k'", 'ula', 'âĢ¦']`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

**GPT-2** — 47 tokens, round-trip ✅
- ids: `[3398, 52, 47134, 1395, 42, 6, 6239, 32, 16953, 573, 2632, 7038, 64, 1138, 375, 349, 2238, 73, 9232, 442, 84, 257, 73, 2815, 72, 356, 2376, 885, 474, 72, 2124, 74, 6, 377, 272, 424, 73, 33442, 343, 356] ...`
- tokens: `['CH', 'U', 'ĠKE', 'ĠX', 'K', "'", 'UL', 'A', 'ĠTi', 'Ġte', 'Ġprop', 'west', 'a', 'Ġmet', 'od', 'ol', 'oo', 'j', 'ika', 'Ġch', 'u', 'Ġa', 'j', 'lin', 'i', 'Ġwe', 'Ġlo', 'Ġke', 'Ġj', 'i', 'Ġx', 'k', "'", 'ul', 'an', 'Ġsu', 'j', 'eri', 'ir', 'Ġwe'] ...`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 40 tokens, round-trip ✅
- ids: `[2198, 52, 11337, 66823, 6, 59169, 23126, 1028, 2047, 11285, 64, 95484, 337, 2689, 73, 11755, 96899, 26514, 3817, 72, 584, 781, 2004, 74985, 865, 74, 6, 51835, 924, 27457, 72, 404, 584, 523, 263, 2963, 597, 6, 5724, 1981]`
- tokens: `['CH', 'U', ' KE', ' XK', "'", 'ULA', ' Ti', ' te', ' prop', 'west', 'a', ' metod', 'ol', 'oo', 'j', 'ika', ' chu', ' aj', 'lin', 'i', ' we', ' lo', ' ke', ' ji', ' x', 'k', "'", 'ulan', ' su', 'jer', 'i', 'ir', ' we', ' ch', 'on', 'len', ' k', "'", 'ula', '…']`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

**GPT-4o / GPT-5.x (o200k_base)** — 38 tokens, round-trip ✅
- ids: `[3583, 52, 20666, 165527, 6, 75328, 21833, 729, 5892, 86, 6507, 47152, 340, 109278, 3113, 29148, 7261, 75, 2363, 581, 1445, 1610, 24235, 1215, 74, 6, 28204, 593, 162713, 380, 581, 549, 263, 3303, 372, 6, 3419, 1131]`
- tokens: `['CH', 'U', ' KE', ' XK', "'", 'ULA', ' Ti', ' te', ' prop', 'w', 'esta', ' metod', 'ol', 'ooj', 'ika', ' chu', ' aj', 'l', 'ini', ' we', ' lo', ' ke', ' ji', ' x', 'k', "'", 'ulan', ' su', 'jeri', 'ir', ' we', ' ch', 'on', 'len', ' k', "'", 'ula', '…']`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

**Gemma 4** — 35 tokens, round-trip ✅
- ids: `[216234, 62574, 98537, 236789, 76308, 17226, 926, 4007, 10958, 236746, 47221, 7898, 4315, 4465, 24822, 10377, 218486, 692, 1510, 1596, 21327, 1123, 236767, 236789, 28361, 222766, 12145, 583, 692, 147832, 3469, 620, 236789, 2903, 237064]`
- tokens: `['CHU', '▁KE', '▁XK', "'", 'ULA', '▁Ti', '▁te', '▁prop', 'west', 'a', '▁metod', 'olo', 'oj', 'ika', '▁chu', '▁aj', 'lini', '▁we', '▁lo', '▁ke', '▁ji', '▁x', 'k', "'", 'ulan', '▁suj', 'eri', 'ir', '▁we', '▁chon', 'len', '▁k', "'", 'ula', '…']`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

**Meta Muse Glimmer** — 38 tokens, round-trip ✅
- ids: `[2995, 65, 71062, 156120, 19, 69181, 21979, 787, 3693, 99, 5087, 28019, 6071, 5114, 4055, 16940, 8396, 88, 2529, 675, 1090, 2110, 24438, 150099, 19, 19750, 819, 86, 9489, 388, 675, 522, 261, 3370, 383, 19, 2758, 1456]`
- tokens: `['CH', 'U', 'ĠKE', 'ĠXK', "'", 'ULA', 'ĠTi', 'Ġte', 'Ġprop', 'w', 'esta', 'Ġmetod', 'olo', 'oj', 'ika', 'Ġchu', 'Ġaj', 'l', 'ini', 'Ġwe', 'Ġlo', 'Ġke', 'Ġji', 'Ġxk', "'", 'ulan', 'Ġsu', 'j', 'eri', 'ir', 'Ġwe', 'Ġch', 'on', 'len', 'Ġk', "'", 'ula', 'âĢ¦']`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

**Mistral Large 3** — 38 tokens, round-trip ❌
- ids: `[7247, 35960, 10164, 1075, 1039, 4614, 3313, 1752, 19778, 12264, 1325, 1304, 1387, 6150, 3659, 1552, 1664, 1117, 2146, 1108, 3598, 35893, 6611, 1106, 2111, 1107, 1039, 1366, 1545, 7657, 13503, 1378, 1808, 124167, 5197, 1107, 1039, 4427]`
- tokens: `['CH', 'UK', 'EX', 'K', "'", 'UL', 'AT', 'ite', 'prop', 'west', 'am', 'et', 'od', 'olo', 'oj', 'ik', 'ach', 'u', 'aj', 'l', 'ini', 'wel', 'oke', 'j', 'ix', 'k', "'", 'ul', 'ans', 'uj', 'eri', 'ir', 'we', 'chon', 'len', 'k', "'", 'ula']`
- decoded: `CHUKEXK'ULATitepropwestametodoloojikachuajliniwelokejixk'ulansujeriirwechonlenk'ula`

**Qwen3.8** — 40 tokens, round-trip ✅
- ids: `[2080, 52, 10767, 63508, 6, 56120, 21631, 979, 1937, 10717, 64, 91124, 335, 2537, 73, 11165, 92486, 24632, 3606, 72, 567, 750, 1895, 71374, 830, 74, 6, 49028, 885, 25518, 72, 396, 567, 509, 263, 2798, 580, 6, 5432, 1873]`
- tokens: `['CH', 'U', 'ĠKE', 'ĠXK', "'", 'ULA', 'ĠTi', 'Ġte', 'Ġprop', 'west', 'a', 'Ġmetod', 'ol', 'oo', 'j', 'ika', 'Ġchu', 'Ġaj', 'lin', 'i', 'Ġwe', 'Ġlo', 'Ġke', 'Ġji', 'Ġx', 'k', "'", 'ulan', 'Ġsu', 'jer', 'i', 'ir', 'Ġwe', 'Ġch', 'on', 'len', 'Ġk', "'", 'ula', 'âĢ¦']`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

**DeepSeek-V4-Flash** — 41 tokens, round-trip ✅
- ids: `[5087, 55, 78422, 2137, 45, 9, 104127, 21502, 823, 6211, 14795, 67, 52823, 331, 6379, 76, 6183, 85634, 35255, 78, 4981, 579, 3330, 2124, 33849, 1527, 77, 9, 29541, 498, 76, 28244, 388, 579, 537, 265, 6321, 473, 9, 4171] ...`
- tokens: `['CH', 'U', 'ĠKE', 'ĠX', 'K', "'", 'ULA', 'ĠTi', 'Ġte', 'Ġprop', 'west', 'a', 'Ġmetod', 'ol', 'oo', 'j', 'ika', 'Ġchu', 'Ġaj', 'l', 'ini', 'Ġwe', 'Ġlo', 'Ġke', 'Ġji', 'Ġx', 'k', "'", 'ulan', 'Ġsu', 'j', 'eri', 'ir', 'Ġwe', 'Ġch', 'on', 'len', 'Ġk', "'", 'ula'] ...`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

**GLM-5.2** — 40 tokens, round-trip ✅
- ids: `[2149, 52, 11085, 65244, 6, 57673, 22268, 1013, 2004, 11034, 64, 93590, 337, 2624, 73, 11491, 94994, 25359, 3732, 72, 582, 775, 1962, 73311, 856, 74, 6, 50402, 913, 26276, 72, 404, 582, 521, 263, 2892, 595, 6, 5607, 1940]`
- tokens: `['CH', 'U', 'ĠKE', 'ĠXK', "'", 'ULA', 'ĠTi', 'Ġte', 'Ġprop', 'west', 'a', 'Ġmetod', 'ol', 'oo', 'j', 'ika', 'Ġchu', 'Ġaj', 'lin', 'i', 'Ġwe', 'Ġlo', 'Ġke', 'Ġji', 'Ġx', 'k', "'", 'ulan', 'Ġsu', 'jer', 'i', 'ir', 'Ġwe', 'Ġch', 'on', 'len', 'Ġk', "'", 'ula', 'âĢ¦']`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[3208, 52, 14096, 2652, 42, 6, 80721, 45147, 1294, 9781, 15144, 64, 2998, 386, 360, 2228, 73, 11897, 650, 84, 32475, 4797, 72, 645, 3706, 2591, 61382, 1288, 74, 6, 39500, 1054, 73, 51791, 446, 645, 650, 263, 5345, 718] ...`
- tokens: `['CH', 'U', 'ĠKE', 'ĠX', 'K', "'", 'ULA', 'ĠTi', 'Ġte', 'Ġprop', 'west', 'a', 'Ġmet', 'od', 'ol', 'oo', 'j', 'ika', 'Ġch', 'u', 'Ġaj', 'lin', 'i', 'Ġwe', 'Ġlo', 'Ġke', 'Ġji', 'Ġx', 'k', "'", 'ulan', 'Ġsu', 'j', 'eri', 'ir', 'Ġwe', 'Ġch', 'on', 'len', 'Ġk'] ...`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

**NLLB-200** — 38 tokens, round-trip ❌
- ids: `[41984, 248233, 128131, 1158, 248152, 248116, 248233, 12355, 2230, 172, 2674, 248083, 2235, 21043, 459, 3031, 319, 1514, 2612, 33461, 659, 437, 264, 850, 397, 248071, 248116, 9159, 327, 65196, 52, 659, 92237, 2429, 8, 248116, 493, 284]`
- tokens: `['▁CH', 'U', '▁KE', '▁X', 'K', "'", 'U', 'LA', '▁Ti', '▁te', '▁prop', 'w', 'esta', '▁metod', 'olo', 'oj', 'ika', '▁chu', '▁aj', 'lini', '▁we', '▁lo', '▁ke', '▁ji', '▁x', 'k', "'", 'ulan', '▁su', 'jeri', 'ir', '▁we', '▁chon', 'len', '▁k', "'", 'ula', '...']`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[70, 75, 88, 35, 78, 72, 35, 91, 78, 42, 88, 79, 68, 35, 87, 108, 35, 119, 104, 35, 115, 117, 114, 115, 122, 104, 118, 119, 100, 35, 112, 104, 119, 114, 103, 114, 111, 114, 114, 109] ...`
- tokens: `['C', 'H', 'U', ' ', 'K', 'E', ' ', 'X', 'K', "'", 'U', 'L', 'A', ' ', 'T', 'i', ' ', 't', 'e', ' ', 'p', 'r', 'o', 'p', 'w', 'e', 's', 't', 'a', ' ', 'm', 'e', 't', 'o', 'd', 'o', 'l', 'o', 'o', 'j'] ...`
- decoded: `CHU KE XK'ULA Ti te propwesta metodoloojika chu ajlini we lo ke ji xk'ulan sujeriir we chonlen k'ula…`

---
### kek — Q'eqchi'

**Source text (first 100 chars):**
> IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…

**Tachiwin (ours)** — 35 tokens, round-trip ✅
- ids: `[4232, 2977, 19863, 4270, 1677, 49042, 5261, 5958, 51296, 30475, 368, 2084, 735, 21428, 3250, 14890, 648, 598, 22989, 662, 6309, 1738, 1087, 50129, 1254, 1423, 577, 6453, 746, 598, 940, 3328, 700, 6738, 1506]`
- tokens: `['IV', '.ĠX', 'kol', 'bâĢĻ', 'al,Ġ', 'utĠx', 'wak', 'les', 'inkil', 'ĠliĠx', 'w', 'anj', 'ik', 'ebâĢĻ', 'ĠliĠ', 'eech', 'ej', 'il', 'Ġnaw', 'om', 'ĠbâĢĻ', 'aan', 'uh', 'om,Ġ', 'liĠ', 'ink', 'âĢĻ', 'aâĢĻĠn', 'aâĢĻ', 'il', 'man', ',Ġl', 'iĠn', 'axk', 'âĢ¦']`
- decoded: `IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…`

**GPT-2** — 59 tokens, round-trip ✅
- ids: `[3824, 13, 1395, 74, 349, 65, 447, 247, 282, 11, 3384, 2124, 86, 461, 829, 676, 346, 7649, 2124, 8149, 73, 522, 65, 447, 247, 7649, 304, 721, 258, 73, 346, 299, 707, 296, 275, 447, 247, 28340, 7456, 296] ...`
- tokens: `['IV', '.', 'ĠX', 'k', 'ol', 'b', 'âĢ', 'Ļ', 'al', ',', 'Ġut', 'Ġx', 'w', 'ak', 'les', 'ink', 'il', 'Ġli', 'Ġx', 'wan', 'j', 'ike', 'b', 'âĢ', 'Ļ', 'Ġli', 'Ġe', 'ec', 'he', 'j', 'il', 'Ġn', 'aw', 'om', 'Ġb', 'âĢ', 'Ļ', 'aan', 'uh', 'om'] ...`
- decoded: `IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 48 tokens, round-trip ✅
- ids: `[3166, 13, 1630, 52552, 65, 529, 278, 11, 8791, 865, 86, 587, 645, 771, 321, 908, 865, 16965, 73, 3043, 65, 529, 908, 37443, 1557, 73, 321, 77016, 316, 293, 40753, 276, 12825, 316, 11, 908, 27513, 40753, 529, 4415] ...`
- tokens: `['IV', '.', ' X', 'kol', 'b', '’', 'al', ',', ' ut', ' x', 'w', 'ak', 'les', 'ink', 'il', ' li', ' x', 'wan', 'j', 'ike', 'b', '’', ' li', ' ee', 'che', 'j', 'il', ' naw', 'om', ' b', '’a', 'an', 'uh', 'om', ',', ' li', ' ink', '’a', '’', ' na'] ...`
- decoded: `IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…`

**GPT-4o / GPT-5.x (o200k_base)** — 46 tokens, round-trip ✅
- ids: `[4478, 13, 2127, 18171, 65, 45224, 11, 4518, 1215, 52925, 1032, 881, 311, 3476, 1215, 10091, 73, 970, 65, 438, 3476, 11662, 926, 73, 311, 114528, 310, 287, 438, 2954, 4370, 310, 11, 3476, 22045, 11401, 438, 898, 14828, 2309] ...`
- tokens: `['IV', '.', ' X', 'kol', 'b', '’al', ',', ' ut', ' x', 'wak', 'les', 'ink', 'il', ' li', ' x', 'wan', 'j', 'ike', 'b', '’', ' li', ' ee', 'che', 'j', 'il', ' naw', 'om', ' b', '’', 'aan', 'uh', 'om', ',', ' li', ' ink', '’a', '’', ' na', '’il', 'man'] ...`
- decoded: `IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…`

**Gemma 4** — 49 tokens, round-trip ✅
- ids: `[3767, 236761, 1684, 19557, 236763, 236858, 514, 236764, 4120, 1123, 74868, 1074, 961, 543, 4510, 1123, 9436, 236804, 985, 236763, 236858, 4510, 42719, 943, 236804, 543, 43296, 542, 518, 236858, 9453, 4293, 542, 236764, 4510, 19764, 236858, 236746, 236858, 1784] ...`
- tokens: `['IV', '.', '▁X', 'kol', 'b', '’', 'al', ',', '▁ut', '▁x', 'wak', 'les', 'ink', 'il', '▁li', '▁x', 'wan', 'j', 'ike', 'b', '’', '▁li', '▁ee', 'che', 'j', 'il', '▁naw', 'om', '▁b', '’', 'aan', 'uh', 'om', ',', '▁li', '▁ink', '’', 'a', '’', '▁na'] ...`
- decoded: `IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…`

**Meta Muse Glimmer** — 46 tokens, round-trip ✅
- ids: `[4162, 26, 1475, 15922, 78, 39523, 24, 3827, 831, 57933, 1010, 1007, 320, 6579, 831, 99, 12783, 558, 1140, 524, 6579, 325, 701, 120735, 320, 138545, 317, 297, 524, 4850, 4472, 317, 24, 6579, 43344, 14258, 524, 1181, 14472, 2581] ...`
- tokens: `['IV', '.', 'ĠX', 'kol', 'b', 'âĢĻal', ',', 'Ġut', 'Ġx', 'wak', 'les', 'ink', 'il', 'Ġli', 'Ġx', 'w', 'anj', 'ik', 'eb', 'âĢĻ', 'Ġli', 'Ġe', 'ec', 'hej', 'il', 'Ġnaw', 'om', 'Ġb', 'âĢĻ', 'aan', 'uh', 'om', ',', 'Ġli', 'Ġink', 'âĢĻa', 'âĢĻ', 'Ġna', 'âĢĻil', 'man'] ...`
- decoded: `IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…`

**Mistral Large 3** — 36 tokens, round-trip ❌
- ids: `[6217, 23059, 16468, 7903, 1044, 1341, 1120, 56885, 2013, 2077, 1525, 2111, 12407, 1106, 2150, 2970, 1386, 1101, 1837, 1106, 1318, 2302, 1119, 3025, 9228, 6786, 1313, 1044, 1978, 91889, 1986, 2703, 61248, 2208, 1120, 1107]`
- tokens: `['IV', '.X', 'kol', 'bal', ',', 'ut', 'x', 'wak', 'les', 'ink', 'ill', 'ix', 'wan', 'j', 'ike', 'bl', 'ie', 'e', 'che', 'j', 'il', 'na', 'w', 'omb', 'aan', 'uh', 'om', ',', 'li', 'inkan', 'ail', 'man', ',l', 'ina', 'x', 'k']`
- decoded: `IV.Xkolbal,utxwaklesinkillixwanjikeblieechejilnawombaanuhom,liinkanailman,linaxk`

**Qwen3.8** — 47 tokens, round-trip ✅
- ids: `[2990, 13, 1543, 49720, 65, 515, 278, 11, 8357, 830, 152738, 624, 741, 319, 870, 830, 16068, 73, 2875, 65, 515, 870, 35142, 1474, 73, 319, 73319, 315, 292, 38341, 276, 12180, 315, 11, 870, 25570, 38341, 515, 4176, 42444] ...`
- tokens: `['IV', '.', 'ĠX', 'kol', 'b', 'âĢĻ', 'al', ',', 'Ġut', 'Ġx', 'wak', 'les', 'ink', 'il', 'Ġli', 'Ġx', 'wan', 'j', 'ike', 'b', 'âĢĻ', 'Ġli', 'Ġee', 'che', 'j', 'il', 'Ġnaw', 'om', 'Ġb', 'âĢĻa', 'an', 'uh', 'om', ',', 'Ġli', 'Ġink', 'âĢĻa', 'âĢĻ', 'Ġna', 'âĢĻil'] ...`
- decoded: `IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…`

**DeepSeek-V4-Flash** — 49 tokens, round-trip ✅
- ids: `[5315, 16, 2137, 25947, 68, 442, 282, 14, 3404, 1527, 115810, 1154, 1143, 321, 9573, 1527, 13316, 76, 1040, 68, 442, 9573, 53746, 1034, 76, 321, 48909, 316, 291, 442, 9191, 5808, 316, 14, 9573, 28428, 442, 67, 442, 3119] ...`
- tokens: `['IV', '.', 'ĠX', 'kol', 'b', 'âĢĻ', 'al', ',', 'Ġut', 'Ġx', 'wak', 'les', 'ink', 'il', 'Ġli', 'Ġx', 'wan', 'j', 'ike', 'b', 'âĢĻ', 'Ġli', 'Ġee', 'che', 'j', 'il', 'Ġnaw', 'om', 'Ġb', 'âĢĻ', 'aan', 'uh', 'om', ',', 'Ġli', 'Ġink', 'âĢĻ', 'a', 'âĢĻ', 'Ġna'] ...`
- decoded: `IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…`

**GLM-5.2** — 48 tokens, round-trip ✅
- ids: `[3090, 13, 1599, 51114, 65, 527, 278, 11, 8620, 856, 86, 585, 642, 766, 321, 898, 856, 16540, 73, 2970, 65, 527, 898, 36159, 1528, 73, 321, 75312, 316, 293, 39438, 276, 12534, 316, 11, 898, 26330, 39438, 527, 4317] ...`
- tokens: `['IV', '.', 'ĠX', 'kol', 'b', 'âĢĻ', 'al', ',', 'Ġut', 'Ġx', 'w', 'ak', 'les', 'ink', 'il', 'Ġli', 'Ġx', 'wan', 'j', 'ike', 'b', 'âĢĻ', 'Ġli', 'Ġee', 'che', 'j', 'il', 'Ġnaw', 'om', 'Ġb', 'âĢĻa', 'an', 'uh', 'om', ',', 'Ġli', 'Ġink', 'âĢĻa', 'âĢĻ', 'Ġna'] ...`
- decoded: `IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…`

**Kimi K2.6** — 51 tokens, round-trip ✅
- ids: `[9590, 13, 2652, 59433, 65, 553, 283, 11, 8513, 1288, 86, 732, 1144, 1096, 334, 1219, 1288, 20204, 73, 4621, 65, 553, 1219, 350, 1209, 265, 73, 334, 326, 1039, 329, 291, 553, 47592, 16248, 329, 11, 1219, 28200, 161537] ...`
- tokens: `['IV', '.', 'ĠX', 'kol', 'b', 'âĢĻ', 'al', ',', 'Ġut', 'Ġx', 'w', 'ak', 'les', 'ink', 'il', 'Ġli', 'Ġx', 'wan', 'j', 'ike', 'b', 'âĢĻ', 'Ġli', 'Ġe', 'ec', 'he', 'j', 'il', 'Ġn', 'aw', 'om', 'Ġb', 'âĢĻ', 'aan', 'uh', 'om', ',', 'Ġli', 'Ġink', 'âĢĻa'] ...`
- decoded: `IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…`

**NLLB-200** — 46 tokens, round-trip ❌
- ids: `[20424, 248075, 1158, 8275, 248076, 3, 41, 248079, 1337, 397, 3301, 606, 1195, 73, 177, 397, 662, 28282, 515, 3, 177, 5156, 21088, 73, 17099, 58, 16, 3, 33031, 821, 58, 248079, 177, 7691, 3, 248060, 3, 62, 3, 147632] ...`
- tokens: `['▁IV', '.', '▁X', 'kol', 'b', '<unk>', 'al', ',', '▁ut', '▁x', 'wak', 'les', 'ink', 'il', '▁li', '▁x', 'wan', 'jik', 'eb', '<unk>', '▁li', '▁ee', 'chej', 'il', '▁naw', 'om', '▁b', '<unk>', 'aan', 'uh', 'om', ',', '▁li', '▁ink', '<unk>', 'a', '<unk>', '▁na', '<unk>', 'ilman'] ...`
- decoded: `IV. Xkolb<unk>al, ut xwaklesinkil li xwanjikeb<unk> li eechejil nawom b<unk>aanuhom, li ink<unk>a<un…`

**ByT5 (pure byte-level)** — 115 tokens, round-trip ✅
- ids: `[76, 89, 49, 35, 91, 110, 114, 111, 101, 229, 131, 156, 100, 111, 47, 35, 120, 119, 35, 123, 122, 100, 110, 111, 104, 118, 108, 113, 110, 108, 111, 35, 111, 108, 35, 123, 122, 100, 113, 109] ...`
- tokens: `['I', 'V', '.', ' ', 'X', 'k', 'o', 'l', 'b', 'â', '\x80', '\x99', 'a', 'l', ',', ' ', 'u', 't', ' ', 'x', 'w', 'a', 'k', 'l', 'e', 's', 'i', 'n', 'k', 'i', 'l', ' ', 'l', 'i', ' ', 'x', 'w', 'a', 'n', 'j'] ...`
- decoded: `IV. Xkolb’al, ut xwaklesinkil li xwanjikeb’ li eechejil nawom b’aanuhom, li ink’a’ na’ilman, li naxk…`

---
### sei — Cmiique Iitom

**Source text (first 100 chars):**
> I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…

**Tachiwin (ours)** — 26 tokens, round-trip ✅
- ids: `[322, 39963, 29749, 37702, 2563, 1710, 668, 1235, 4229, 1088, 5008, 28441, 56652, 20552, 1083, 661, 1744, 3892, 8250, 6852, 7596, 1207, 9949, 672, 653, 1506]`
- tokens: `['I', '.ĠXi', 'icaĠquihĠquiistox', 'ĠquihĠhant', 'Ġit', 'iĠh', 'ay', 'ai', 'iĠqui', 'jĠ', 'itiĠ', 'coiiĠ', 'coi,Ġt', 'aaxĠ', 'ooĠ', 'se', 'eheĠ', 'cÃ¶', 'oco', 'aaj', 'Ġih', 'aĠh', 'a.ĠH', 'ant', 'Ġx', 'âĢ¦']`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

**GPT-2** — 45 tokens, round-trip ✅
- ids: `[40, 13, 21313, 3970, 627, 4449, 45567, 396, 1140, 627, 4449, 289, 415, 340, 72, 27678, 42648, 627, 2926, 340, 72, 763, 4178, 763, 72, 11, 20486, 897, 267, 78, 766, 258, 269, 9101, 420, 12162, 1228, 1312, 3099, 387] ...`
- tokens: `['I', '.', 'ĠXi', 'ica', 'Ġqu', 'ih', 'Ġqui', 'ist', 'ox', 'Ġqu', 'ih', 'Ġh', 'ant', 'Ġit', 'i', 'Ġhay', 'aii', 'Ġqu', 'ij', 'Ġit', 'i', 'Ġco', 'ii', 'Ġco', 'i', ',', 'Ġta', 'ax', 'Ġo', 'o', 'Ġsee', 'he', 'Ġc', 'Ã¶', 'oc', 'oa', 'aj', 'Ġi', 'ha', 'Ġha'] ...`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 44 tokens, round-trip ✅
- ids: `[40, 13, 43526, 3074, 934, 7141, 7930, 380, 5241, 934, 7141, 305, 519, 433, 72, 18137, 2192, 72, 934, 3251, 433, 72, 1080, 3893, 1080, 72, 11, 9637, 710, 57009, 1518, 383, 272, 3029, 34402, 1662, 602, 4317, 6520, 13] ...`
- tokens: `['I', '.', ' Xi', 'ica', ' qu', 'ih', ' qui', 'ist', 'ox', ' qu', 'ih', ' h', 'ant', ' it', 'i', ' hay', 'ai', 'i', ' qu', 'ij', ' it', 'i', ' co', 'ii', ' co', 'i', ',', ' ta', 'ax', ' oo', ' see', 'he', ' c', 'ö', 'ocoa', 'aj', ' i', 'ha', ' ha', '.'] ...`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

**GPT-4o / GPT-5.x (o200k_base)** — 40 tokens, round-trip ✅
- ids: `[40, 13, 57500, 1578, 474, 2431, 2780, 421, 1233, 474, 2431, 99848, 58775, 8312, 1361, 72, 474, 681, 58775, 1407, 3573, 188503, 11, 2868, 1362, 9217, 1921, 273, 274, 573, 153952, 1255, 575, 1716, 2472, 13, 487, 493, 1215, 1131]`
- tokens: `['I', '.', ' Xi', 'ica', ' qu', 'ih', ' qui', 'ist', 'ox', ' qu', 'ih', ' hant', ' iti', ' hay', 'ai', 'i', ' qu', 'ij', ' iti', ' co', 'ii', ' coi', ',', ' ta', 'ax', ' oo', ' see', 'he', ' c', 'ö', 'ocoa', 'aj', ' i', 'ha', ' ha', '.', ' H', 'ant', ' x', '…']`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[236777, 236761, 41940, 1614, 690, 2839, 2947, 617, 1169, 690, 2839, 534, 638, 59619, 7839, 63808, 690, 1636, 59619, 1028, 3436, 75122, 236764, 5787, 1124, 37303, 1460, 499, 505, 237001, 8714, 236746, 1196, 177216, 678, 236761, 640, 638, 1123, 237064]`
- tokens: `['I', '.', '▁Xi', 'ica', '▁qu', 'ih', '▁qui', 'ist', 'ox', '▁qu', 'ih', '▁h', 'ant', '▁iti', '▁hay', 'aii', '▁qu', 'ij', '▁iti', '▁co', 'ii', '▁coi', ',', '▁ta', 'ax', '▁oo', '▁see', 'he', '▁c', 'ö', 'oco', 'a', 'aj', '▁iha', '▁ha', '.', '▁H', 'ant', '▁x', '…']`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

**Meta Muse Glimmer** — 41 tokens, round-trip ✅
- ids: `[53, 26, 51595, 1572, 472, 3075, 3236, 395, 7981, 472, 3075, 327, 503, 196743, 7302, 1128, 85, 472, 1170, 196743, 1122, 2778, 59334, 24, 4832, 842, 39202, 2556, 274, 271, 828, 63134, 993, 597, 2200, 2818, 26, 465, 503, 831] ...`
- tokens: `['I', '.', 'ĠXi', 'ica', 'Ġqu', 'ih', 'Ġqui', 'ist', 'ox', 'Ġqu', 'ih', 'Ġh', 'ant', 'Ġiti', 'Ġhay', 'ai', 'i', 'Ġqu', 'ij', 'Ġiti', 'Ġco', 'ii', 'Ġcoi', ',', 'Ġta', 'ax', 'Ġoo', 'Ġsee', 'he', 'Ġc', 'Ã¶', 'ocoa', 'aj', 'Ġi', 'ha', 'Ġha', '.', 'ĠH', 'ant', 'Ġx'] ...`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

**Mistral Large 3** — 40 tokens, round-trip ❌
- ids: `[1073, 23059, 1105, 2459, 1348, 4183, 19780, 1416, 3155, 1348, 4183, 1104, 1450, 1276, 4183, 1417, 2464, 6358, 2043, 1276, 2934, 1105, 2934, 1105, 1044, 2083, 2753, 1111, 1842, 1101, 1268, 1099, 1246, 75874, 2146, 4183, 13090, 12015, 1450, 1120]`
- tokens: `['I', '.X', 'i', 'ica', 'qu', 'ih', 'qui', 'ist', 'ox', 'qu', 'ih', 'h', 'ant', 'it', 'ih', 'ay', 'ai', 'iqu', 'ij', 'it', 'ico', 'i', 'ico', 'i', ',', 'ta', 'ax', 'o', 'ose', 'e', 'he', 'c', 'ö', 'ocoa', 'aj', 'ih', 'aha', '.H', 'ant', 'x']`
- decoded: `I.Xiicaquihquiistoxquihhantitihayaiiquijiticoiicoi,taaxooseehecöocoaajihaha.Hantx`

**Qwen3.8** — 41 tokens, round-trip ✅
- ids: `[40, 13, 41016, 2906, 893, 6778, 7528, 375, 4967, 893, 6778, 304, 505, 204941, 17143, 2075, 72, 893, 3071, 204941, 1027, 3680, 172497, 11, 9171, 686, 54035, 1436, 377, 272, 2862, 32199, 1573, 585, 4084, 6185, 13, 462, 505, 830] ...`
- tokens: `['I', '.', 'ĠXi', 'ica', 'Ġqu', 'ih', 'Ġqui', 'ist', 'ox', 'Ġqu', 'ih', 'Ġh', 'ant', 'Ġiti', 'Ġhay', 'ai', 'i', 'Ġqu', 'ij', 'Ġiti', 'Ġco', 'ii', 'Ġcoi', ',', 'Ġta', 'ax', 'Ġoo', 'Ġsee', 'he', 'Ġc', 'Ã¶', 'ocoa', 'aj', 'Ġi', 'ha', 'Ġha', '.', 'ĠH', 'ant', 'Ġx'] ...`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

**DeepSeek-V4-Flash** — 46 tokens, round-trip ✅
- ids: `[43, 16, 49144, 3309, 645, 3879, 6101, 435, 1876, 645, 3879, 310, 479, 436, 75, 19008, 2238, 75, 645, 2047, 436, 75, 1218, 4268, 1218, 75, 14, 7875, 1325, 277, 81, 1762, 263, 274, 2061, 484, 12514, 1587, 1008, 4059] ...`
- tokens: `['I', '.', 'ĠXi', 'ica', 'Ġqu', 'ih', 'Ġqui', 'ist', 'ox', 'Ġqu', 'ih', 'Ġh', 'ant', 'Ġit', 'i', 'Ġhay', 'ai', 'i', 'Ġqu', 'ij', 'Ġit', 'i', 'Ġco', 'ii', 'Ġco', 'i', ',', 'Ġta', 'ax', 'Ġo', 'o', 'Ġsee', 'he', 'Ġc', 'Ã¶', 'oc', 'oa', 'aj', 'Ġi', 'ha'] ...`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

**GLM-5.2** — 41 tokens, round-trip ✅
- ids: `[40, 13, 42183, 3001, 922, 6996, 7774, 380, 5131, 922, 6996, 305, 517, 142190, 17644, 2143, 72, 922, 3172, 142190, 1062, 3808, 144712, 11, 9446, 706, 55533, 1490, 383, 272, 2956, 33142, 1630, 600, 4223, 6386, 13, 472, 517, 856] ...`
- tokens: `['I', '.', 'ĠXi', 'ica', 'Ġqu', 'ih', 'Ġqui', 'ist', 'ox', 'Ġqu', 'ih', 'Ġh', 'ant', 'Ġiti', 'Ġhay', 'ai', 'i', 'Ġqu', 'ij', 'Ġiti', 'Ġco', 'ii', 'Ġcoi', ',', 'Ġta', 'ax', 'Ġoo', 'Ġsee', 'he', 'Ġc', 'Ã¶', 'ocoa', 'aj', 'Ġi', 'ha', 'Ġha', '.', 'ĠH', 'ant', 'Ġx'] ...`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

**Kimi K2.6** — 44 tokens, round-trip ✅
- ids: `[40, 13, 96200, 5122, 1329, 6175, 24856, 461, 1691, 1329, 6175, 324, 632, 483, 72, 41691, 3217, 72, 1329, 3694, 483, 72, 2380, 6538, 2380, 72, 11, 17653, 1099, 106175, 2050, 265, 275, 5954, 67648, 2835, 1032, 4581, 10612, 13] ...`
- tokens: `['I', '.', 'ĠXi', 'ica', 'Ġqu', 'ih', 'Ġqui', 'ist', 'ox', 'Ġqu', 'ih', 'Ġh', 'ant', 'Ġit', 'i', 'Ġhay', 'ai', 'i', 'Ġqu', 'ij', 'Ġit', 'i', 'Ġco', 'ii', 'Ġco', 'i', ',', 'Ġta', 'ax', 'Ġoo', 'Ġsee', 'he', 'Ġc', 'Ã¶', 'ocoa', 'aj', 'Ġi', 'ha', 'Ġha', '.'] ...`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

**NLLB-200** — 41 tokens, round-trip ❌
- ids: `[117, 248075, 1158, 3386, 314, 196, 1290, 2502, 10649, 248153, 196, 1290, 28, 302, 1587, 21221, 3386, 2502, 248086, 1587, 922, 3386, 49558, 248079, 5370, 248153, 2781, 4359, 110, 29, 248224, 100351, 2282, 248086, 76793, 245, 248075, 166, 302, 397] ...`
- tokens: `['▁I', '.', '▁X', 'ii', 'ca', '▁qu', 'ih', '▁qui', 'isto', 'x', '▁qu', 'ih', '▁h', 'ant', '▁iti', '▁haya', 'ii', '▁qui', 'j', '▁iti', '▁co', 'ii', '▁coi', ',', '▁taa', 'x', '▁oo', '▁see', 'he', '▁c', 'ö', 'oco', 'aa', 'j', '▁iha', '▁ha', '.', '▁H', 'ant', '▁x'] ...`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

**ByT5 (pure byte-level)** — 104 tokens, round-trip ✅
- ids: `[76, 49, 35, 91, 108, 108, 102, 100, 35, 116, 120, 108, 107, 35, 116, 120, 108, 108, 118, 119, 114, 123, 35, 116, 120, 108, 107, 35, 107, 100, 113, 119, 35, 108, 119, 108, 35, 107, 100, 124] ...`
- tokens: `['I', '.', ' ', 'X', 'i', 'i', 'c', 'a', ' ', 'q', 'u', 'i', 'h', ' ', 'q', 'u', 'i', 'i', 's', 't', 'o', 'x', ' ', 'q', 'u', 'i', 'h', ' ', 'h', 'a', 'n', 't', ' ', 'i', 't', 'i', ' ', 'h', 'a', 'y'] ...`
- decoded: `I. Xiica quih quiistox quih hant iti hayaii quij iti coii coi, taax oo seehe cöocoaaj iha ha. Hant x…`

---
### thh — ralámuli raicha

**Source text (first 100 chars):**
> A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …

**Tachiwin (ours)** — 35 tokens, round-trip ✅
- ids: `[40937, 1583, 565, 25156, 22106, 1568, 730, 22883, 368, 26735, 2404, 14192, 589, 1710, 1123, 45725, 29375, 566, 556, 4332, 764, 25811, 8230, 817, 801, 880, 626, 591, 2287, 10229, 862, 817, 735, 1073, 1506]`
- tokens: `['AĠt', 'aaĠn', 'ÃŃ', 'waÂ´', 'miĠj', 'ÃºĠ', 'aĠm', 'aĠnÃŃ', 'w', 'aĠmal', 'ÃŃs', 'aĠmak', 'Ã³', 'iĠh', 'ect', 'Ã¡reasĠ', 'mapuĠ', 'on', 'Ã¡', 'Ġich', 'Ã¡Ġ', 'algod', 'Ã³n.Ġ', 'aĠb', 'aw', 'ÃŃĠ', 'ro', 'Ã©', 'kaĠ', 'ichi', 'sa', 'aĠb', 'ik', 'ÃŃaĠ', 'âĢ¦']`
- decoded: `A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …`

**GPT-2** — 52 tokens, round-trip ✅
- ids: `[32, 256, 7252, 299, 8836, 10247, 18265, 11632, 474, 21356, 257, 17266, 299, 8836, 10247, 6428, 8836, 11400, 285, 461, 10205, 72, 35246, 6557, 260, 292, 3975, 84, 319, 6557, 220, 488, 6557, 435, 25344, 18840, 13, 257, 275, 707] ...`
- tokens: `['A', 'Ġt', 'aa', 'Ġn', 'ÃŃ', 'wa', 'Â´', 'mi', 'Ġj', 'Ãº', 'Ġa', 'Ġma', 'Ġn', 'ÃŃ', 'wa', 'Ġmal', 'ÃŃ', 'sa', 'Ġm', 'ak', 'Ã³', 'i', 'Ġhect', 'Ã¡', 're', 'as', 'Ġmap', 'u', 'Ġon', 'Ã¡', 'Ġ', 'ich', 'Ã¡', 'Ġal', 'god', 'Ã³n', '.', 'Ġa', 'Ġb', 'aw'] ...`
- decoded: `A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 47 tokens, round-trip ✅
- ids: `[32, 259, 5418, 308, 2483, 10196, 29211, 8318, 503, 6792, 264, 7643, 308, 2483, 10196, 8811, 2483, 9258, 52016, 1832, 72, 48101, 1995, 51518, 2472, 84, 389, 1995, 10864, 1995, 17797, 347, 3244, 13, 264, 293, 675, 2483, 938, 978] ...`
- tokens: `['A', ' t', 'aa', ' n', 'í', 'wa', '´', 'mi', ' j', 'ú', ' a', ' ma', ' n', 'í', 'wa', ' mal', 'í', 'sa', ' mak', 'ó', 'i', ' hect', 'á', 'reas', ' map', 'u', ' on', 'á', ' ich', 'á', ' alg', 'od', 'ón', '.', ' a', ' b', 'aw', 'í', ' ro', 'é'] ...`
- decoded: `A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …`

**GPT-4o / GPT-5.x (o200k_base)** — 38 tokens, round-trip ✅
- ids: `[32, 135140, 22340, 1708, 14737, 3900, 122214, 261, 831, 22340, 1708, 3849, 556, 4578, 1902, 61153, 58047, 449, 20712, 4014, 84, 402, 449, 4629, 449, 183253, 13, 261, 40476, 556, 974, 377, 1854, 4629, 92664, 35359, 2588, 3762]`
- tokens: `['A', ' taa', ' ní', 'wa', '´', 'mi', ' jú', ' a', ' ma', ' ní', 'wa', ' mal', 'í', 'sa', ' mak', 'ói', ' hect', 'á', 'reas', ' map', 'u', ' on', 'á', ' ich', 'á', ' algodón', '.', ' a', ' baw', 'í', ' ro', 'é', 'ka', ' ich', 'isaa', ' bik', 'ía', ' …']`
- decoded: `A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …`

**Gemma 4** — 39 tokens, round-trip ✅
- ids: `[236776, 5787, 236746, 74242, 3886, 239111, 1327, 124814, 496, 3504, 74242, 3886, 4405, 236928, 4834, 17216, 46631, 39011, 232271, 4187, 236756, 580, 236898, 6838, 236898, 161422, 236761, 496, 128462, 236928, 935, 236859, 2339, 6838, 5287, 236746, 32629, 2516, 7881]`
- tokens: `['A', '▁ta', 'a', '▁ní', 'wa', '´', 'mi', '▁jú', '▁a', '▁ma', '▁ní', 'wa', '▁mal', 'í', 'sa', '▁mak', 'ói', '▁hect', 'áreas', '▁map', 'u', '▁on', 'á', '▁ich', 'á', '▁algodón', '.', '▁a', '▁baw', 'í', '▁ro', 'é', 'ka', '▁ich', 'isa', 'a', '▁bik', 'ía', '▁…']`
- decoded: `A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …`

**Meta Muse Glimmer** — 39 tokens, round-trip ✅
- ids: `[45, 4832, 77, 59327, 2945, 23900, 3652, 85295, 262, 2228, 59327, 2945, 5175, 5670, 77, 2782, 31442, 167470, 3646, 97, 436, 463, 5780, 463, 3463, 360, 4786, 26, 262, 33253, 561, 798, 190650, 5780, 5276, 77, 135582, 2179, 4410]`
- tokens: `['A', 'Ġta', 'a', 'ĠnÃŃ', 'wa', 'Â´', 'mi', 'ĠjÃº', 'Ġa', 'Ġma', 'ĠnÃŃ', 'wa', 'Ġmal', 'ÃŃs', 'a', 'Ġmak', 'Ã³i', 'ĠhectÃ¡reas', 'Ġmap', 'u', 'Ġon', 'Ã¡', 'Ġich', 'Ã¡', 'Ġalg', 'od', 'Ã³n', '.', 'Ġa', 'Ġbaw', 'ÃŃ', 'Ġro', 'Ã©ka', 'Ġich', 'isa', 'a', 'Ġbik', 'ÃŃa', 'ĠâĢ¦']`
- decoded: `A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …`

**Mistral Large 3** — 44 tokens, round-trip ❌
- ids: `[1065, 2083, 1271, 1237, 4761, 1180, 1109, 2043, 1250, 10833, 1237, 1119, 1325, 1279, 1237, 43352, 1489, 1243, 31769, 1316, 1225, 17401, 7359, 1117, 1263, 1225, 1521, 1225, 1279, 31033, 1243, 1110, 108585, 3026, 1237, 1291, 1233, 3002, 1521, 7795] ...`
- tokens: `['A', 'ta', 'an', 'í', 'wa', '´', 'm', 'ij', 'ú', 'aman', 'í', 'w', 'am', 'al', 'í', 'sam', 'ak', 'ó', 'ihe', 'ct', 'á', 'reas', 'map', 'u', 'on', 'á', 'ich', 'á', 'al', 'god', 'ó', 'n', '.ab', 'aw', 'í', 'ro', 'é', 'ka', 'ich', 'isa'] ...`
- decoded: `Ataaníwa´mijúamaníwamalísamakóihectáreasmapuonáicháalgodón.abawíroékaichisaabikía`

**Qwen3.8** — 41 tokens, round-trip ✅
- ids: `[32, 259, 5137, 180413, 9696, 27199, 7898, 202380, 264, 7256, 180413, 9696, 8377, 2347, 8808, 49204, 150259, 45432, 1886, 48721, 2336, 84, 383, 1886, 10323, 1886, 227541, 13, 264, 292, 654, 2347, 897, 933, 4405, 10323, 284, 5137, 36302, 7196] ...`
- tokens: `['A', 'Ġt', 'aa', 'ĠnÃŃ', 'wa', 'Â´', 'mi', 'ĠjÃº', 'Ġa', 'Ġma', 'ĠnÃŃ', 'wa', 'Ġmal', 'ÃŃ', 'sa', 'Ġmak', 'Ã³i', 'Ġhect', 'Ã¡', 'reas', 'Ġmap', 'u', 'Ġon', 'Ã¡', 'Ġich', 'Ã¡', 'ĠalgodÃ³n', '.', 'Ġa', 'Ġb', 'aw', 'ÃŃ', 'Ġro', 'Ã©', 'ka', 'Ġich', 'is', 'aa', 'Ġbik', 'ÃŃa'] ...`
- decoded: `A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …`

**DeepSeek-V4-Flash** — 42 tokens, round-trip ✅
- ids: `[35, 259, 7478, 80842, 5946, 18636, 7216, 117265, 260, 5164, 80842, 5946, 7332, 1033, 12872, 39269, 86099, 28370, 973, 28894, 6403, 87, 377, 973, 16363, 973, 19560, 401, 2320, 16, 260, 101218, 1033, 920, 619, 3332, 16363, 278, 7478, 109734] ...`
- tokens: `['A', 'Ġt', 'aa', 'ĠnÃŃ', 'wa', 'Â´', 'mi', 'ĠjÃº', 'Ġa', 'Ġma', 'ĠnÃŃ', 'wa', 'Ġmal', 'ÃŃ', 'sa', 'Ġmak', 'Ã³i', 'Ġhect', 'Ã¡', 'reas', 'Ġmap', 'u', 'Ġon', 'Ã¡', 'Ġich', 'Ã¡', 'Ġalg', 'od', 'Ã³n', '.', 'Ġa', 'Ġbaw', 'ÃŃ', 'Ġro', 'Ã©', 'ka', 'Ġich', 'is', 'aa', 'Ġbik'] ...`
- decoded: `A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …`

**GLM-5.2** — 44 tokens, round-trip ✅
- ids: `[32, 259, 5305, 140174, 9986, 28014, 8154, 502, 6654, 264, 7491, 140174, 9986, 8640, 2426, 9078, 50583, 133458, 46711, 1953, 50088, 2415, 84, 389, 1953, 10633, 1953, 17323, 347, 3165, 13, 264, 293, 672, 2426, 926, 963, 4554, 10633, 285] ...`
- tokens: `['A', 'Ġt', 'aa', 'ĠnÃŃ', 'wa', 'Â´', 'mi', 'Ġj', 'Ãº', 'Ġa', 'Ġma', 'ĠnÃŃ', 'wa', 'Ġmal', 'ÃŃ', 'sa', 'Ġmak', 'Ã³i', 'Ġhect', 'Ã¡', 'reas', 'Ġmap', 'u', 'Ġon', 'Ã¡', 'Ġich', 'Ã¡', 'Ġalg', 'od', 'Ã³n', '.', 'Ġa', 'Ġb', 'aw', 'ÃŃ', 'Ġro', 'Ã©', 'ka', 'Ġich', 'is'] ...`
- decoded: `A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …`

**Kimi K2.6** — 45 tokens, round-trip ✅
- ids: `[32, 258, 7028, 99263, 14305, 36557, 8689, 712, 9654, 261, 14009, 99263, 14305, 15510, 3831, 12140, 53581, 3752, 72, 79541, 3187, 86253, 4421, 84, 418, 3187, 64442, 3187, 499, 29961, 20693, 13, 261, 291, 1039, 3831, 1314, 1941, 6296, 64442] ...`
- tokens: `['A', 'Ġt', 'aa', 'ĠnÃŃ', 'wa', 'Â´', 'mi', 'Ġj', 'Ãº', 'Ġa', 'Ġma', 'ĠnÃŃ', 'wa', 'Ġmal', 'ÃŃ', 'sa', 'Ġmak', 'Ã³', 'i', 'Ġhect', 'Ã¡', 'reas', 'Ġmap', 'u', 'Ġon', 'Ã¡', 'Ġich', 'Ã¡', 'Ġal', 'god', 'Ã³n', '.', 'Ġa', 'Ġb', 'aw', 'ÃŃ', 'Ġro', 'Ã©', 'ka', 'Ġich'] ...`
- decoded: `A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …`

**NLLB-200** — 38 tokens, round-trip ❌
- ids: `[70, 5370, 2116, 80, 77190, 517, 51286, 9, 112, 2116, 80, 1656, 248159, 209, 732, 30240, 204591, 248140, 32479, 147402, 281, 248140, 2979, 248140, 7171, 129, 611, 248075, 9, 28766, 248159, 1269, 58184, 2979, 20908, 5578, 1572, 622]`
- tokens: `['▁A', '▁taa', '▁ní', 'wa', '▁́', 'mi', '▁jú', '▁a', '▁ma', '▁ní', 'wa', '▁mal', 'í', 'sa', '▁mak', 'ói', '▁hect', 'á', 'reas', '▁mapu', '▁on', 'á', '▁ich', 'á', '▁alg', 'od', 'ón', '.', '▁a', '▁baw', 'í', '▁ro', 'éka', '▁ich', 'isaa', '▁bik', 'ía', '▁...']`
- decoded: `A taa níwa ́mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía…`

**ByT5 (pure byte-level)** — 116 tokens, round-trip ✅
- ids: `[68, 35, 119, 100, 100, 35, 113, 198, 176, 122, 100, 197, 183, 112, 108, 35, 109, 198, 189, 35, 100, 35, 112, 100, 35, 113, 198, 176, 122, 100, 35, 112, 100, 111, 198, 176, 118, 100, 35, 112] ...`
- tokens: `['A', ' ', 't', 'a', 'a', ' ', 'n', 'Ã', '\xad', 'w', 'a', 'Â', '´', 'm', 'i', ' ', 'j', 'Ã', 'º', ' ', 'a', ' ', 'm', 'a', ' ', 'n', 'Ã', '\xad', 'w', 'a', ' ', 'm', 'a', 'l', 'Ã', '\xad', 's', 'a', ' ', 'm'] ...`
- decoded: `A taa níwa´mi jú a ma níwa malísa makói hectáreas mapu oná ichá algodón. a bawí roéka ichisaa bikía …`

---
### tar — Ralámuli raꞌíchala

**Source text (first 100 chars):**
> OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…

**Tachiwin (ours)** — 52 tokens, round-trip ✅
- ids: `[328, 2415, 331, 8720, 2433, 322, 1162, 2215, 16209, 336, 28289, 12091, 1554, 7713, 20705, 1062, 50014, 4934, 8027, 318, 1062, 319, 13500, 63728, 2186, 2680, 36722, 4934, 10936, 318, 1046, 36722, 27935, 18821, 34185, 3096, 11159, 322, 1241, 1581] ...`
- tokens: `['O', 'SI', 'R', 'Ãļ', 'AM', 'I', 'ĠM', 'AC', 'HI', 'W', 'AME', ',ĠR', 'AL', 'OM', 'ALI', 'ĠA', 'âĢĻL', 'Ãį', 'GU', 'E', 'ĠA', 'F', 'ROM', 'EXICAN', 'AS', 'ĠG', 'UW', 'Ãį', 'RAM', 'E', 'ĠS', 'UW', 'AW', 'AG', 'AĠA', 'MP', 'IK', 'I', 'ĠJ', 'EN'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…`

**GPT-2** — 56 tokens, round-trip ✅
- ids: `[2640, 4663, 127, 248, 43870, 337, 16219, 40, 54, 10067, 11, 371, 1847, 2662, 1847, 40, 317, 447, 247, 43, 38638, 38, 8924, 317, 10913, 2662, 6369, 42710, 1921, 19348, 54, 38638, 49, 10067, 13558, 54, 12298, 4760, 32, 3001] ...`
- tokens: `['OS', 'IR', 'Ã', 'ļ', 'AMI', 'ĠM', 'ACH', 'I', 'W', 'AME', ',', 'ĠR', 'AL', 'OM', 'AL', 'I', 'ĠA', 'âĢ', 'Ļ', 'L', 'Ãį', 'G', 'UE', 'ĠA', 'FR', 'OM', 'EX', 'ICAN', 'AS', 'ĠGU', 'W', 'Ãį', 'R', 'AME', 'ĠSU', 'W', 'AW', 'AG', 'A', 'ĠAM'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 53 tokens, round-trip ✅
- ids: `[3204, 2871, 71594, 67668, 386, 12137, 82396, 2797, 11, 432, 984, 1937, 984, 40, 362, 529, 43, 53320, 38, 2279, 20479, 3442, 3337, 1341, 1111, 1950, 46372, 54, 53320, 49, 2797, 15857, 54, 14757, 1929, 32, 6912, 1932, 82071, 622] ...`
- tokens: `['OS', 'IR', 'Ú', 'AMI', ' M', 'ACH', 'IW', 'AME', ',', ' R', 'AL', 'OM', 'AL', 'I', ' A', '’', 'L', 'Í', 'G', 'UE', ' AF', 'ROM', 'EX', 'IC', 'AN', 'AS', ' GU', 'W', 'Í', 'R', 'AME', ' SU', 'W', 'AW', 'AG', 'A', ' AM', 'PI', 'KI', ' J'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…`

**GPT-4o / GPT-5.x (o200k_base)** — 50 tokens, round-trip ✅
- ids: `[3360, 4368, 20136, 98564, 175930, 103671, 5105, 11, 460, 1483, 2760, 74878, 355, 438, 43, 8463, 38, 3827, 29250, 6443, 3922, 2022, 1499, 2158, 48526, 54, 8463, 49, 5105, 19457, 54, 24853, 106084, 7219, 5479, 66495, 643, 62548, 27506, 866] ...`
- tokens: `['OS', 'IR', 'Ú', 'AMI', ' MACH', 'IW', 'AME', ',', ' R', 'AL', 'OM', 'ALI', ' A', '’', 'L', 'Í', 'G', 'UE', ' AF', 'ROM', 'EX', 'IC', 'AN', 'AS', ' GU', 'W', 'Í', 'R', 'AME', ' SU', 'W', 'AW', 'AGA', ' AM', 'PI', 'KI', ' J', 'ENA', ' EP', 'ER'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…`

**Gemma 4** — 48 tokens, round-trip ✅
- ids: `[3354, 3359, 239403, 65307, 47653, 99543, 8139, 236764, 184942, 4206, 51700, 562, 236858, 236798, 238999, 236823, 4708, 18026, 8177, 2201, 219396, 2371, 37518, 236824, 238999, 4849, 236788, 15625, 14015, 236824, 75732, 8151, 3516, 41410, 730, 80541, 645, 10890, 237642, 22547] ...`
- tokens: `['OS', 'IR', 'Ú', 'AMI', '▁MACH', 'IW', 'AME', ',', '▁RAL', 'OM', 'ALI', '▁A', '’', 'L', 'Í', 'G', 'UE', '▁AF', 'ROM', 'EX', 'ICAN', 'AS', '▁GU', 'W', 'Í', 'RAM', 'E', '▁SU', 'WA', 'W', 'AGA', '▁AM', 'PI', 'KI', '▁J', 'ENA', '▁E', 'PER', 'É', 'LI'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…`

**Meta Muse Glimmer** — 51 tokens, round-trip ✅
- ids: `[3154, 3516, 28652, 90162, 376, 18840, 101891, 5155, 24, 423, 1294, 2539, 118935, 352, 524, 56, 16302, 51, 4021, 24477, 6681, 3995, 1899, 1442, 2082, 48337, 67, 16302, 62, 5155, 32851, 26599, 67, 73054, 7810, 3920, 45222, 605, 74277, 427] ...`
- tokens: `['OS', 'IR', 'Ãļ', 'AMI', 'ĠM', 'ACH', 'IW', 'AME', ',', 'ĠR', 'AL', 'OM', 'ALI', 'ĠA', 'âĢĻ', 'L', 'Ãį', 'G', 'UE', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠGU', 'W', 'Ãį', 'R', 'AME', 'ĠSU', 'WA', 'W', 'AGA', 'ĠAM', 'PI', 'KI', 'ĠJ', 'ENA', 'ĠE'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…`

**Mistral Large 3** — 52 tokens, round-trip ❌
- ids: `[6964, 9474, 1218, 6758, 10667, 5193, 56611, 32111, 5180, 61535, 4286, 11135, 4286, 33057, 1205, 1071, 8489, 12763, 4755, 5180, 1088, 6048, 1065, 3251, 29834, 1085, 1087, 1205, 94686, 50885, 32111, 1087, 6970, 1065, 6758, 5119, 1075, 1073, 1074, 1069] ...`
- tokens: `['OS', 'IR', 'Ú', 'AM', 'IM', 'AC', 'HI', 'WA', 'ME', ',R', 'AL', 'OM', 'AL', 'IAL', 'Í', 'G', 'UE', 'AF', 'RO', 'ME', 'X', 'IC', 'A', 'NA', 'SG', 'U', 'W', 'Í', 'RAME', 'SU', 'WA', 'W', 'AG', 'A', 'AM', 'PI', 'K', 'I', 'J', 'E'] ...`
- decoded: `OSIRÚAMIMACHIWAME,RALOMALIALÍGUEAFROMEXICANASGUWÍRAMESUWAWAGAAMPIKIJENAEPERÉLI,ALOÉNAWÍ`

**Qwen3.8** — 51 tokens, round-trip ✅
- ids: `[3026, 2712, 68113, 64318, 380, 11534, 78493, 2642, 11, 423, 939, 1833, 174010, 357, 515, 43, 50467, 38, 2158, 19280, 3252, 3152, 1271, 1058, 1846, 43763, 54, 50467, 49, 2642, 15035, 54, 14006, 193285, 6556, 1828, 78179, 604, 74180, 458] ...`
- tokens: `['OS', 'IR', 'Ãļ', 'AMI', 'ĠM', 'ACH', 'IW', 'AME', ',', 'ĠR', 'AL', 'OM', 'ALI', 'ĠA', 'âĢĻ', 'L', 'Ãį', 'G', 'UE', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠGU', 'W', 'Ãį', 'R', 'AME', 'ĠSU', 'W', 'AW', 'AGA', 'ĠAM', 'PI', 'KI', 'ĠJ', 'ENA', 'ĠE'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…`

**DeepSeek-V4-Flash** — 52 tokens, round-trip ✅
- ids: `[4687, 6290, 61767, 105321, 373, 26601, 109344, 28259, 14, 433, 2570, 7239, 2570, 43, 334, 442, 46, 34004, 41, 11698, 26174, 12080, 9022, 2848, 2551, 2726, 63182, 57, 34004, 52, 28259, 20677, 29388, 57, 89240, 58628, 27976, 43, 552, 87777] ...`
- tokens: `['OS', 'IR', 'Ãļ', 'AMI', 'ĠM', 'ACH', 'IW', 'AME', ',', 'ĠR', 'AL', 'OM', 'AL', 'I', 'ĠA', 'âĢĻ', 'L', 'Ãį', 'G', 'UE', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠGU', 'W', 'Ãį', 'R', 'AME', 'ĠSU', 'WA', 'W', 'AGA', 'ĠAMP', 'IK', 'I', 'ĠJ', 'ENA'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…`

**GLM-5.2** — 53 tokens, round-trip ✅
- ids: `[3126, 2801, 69969, 66083, 386, 11867, 80635, 2729, 11, 431, 969, 1898, 969, 40, 362, 527, 43, 51877, 38, 2230, 19847, 3361, 3257, 1317, 1093, 1911, 45004, 54, 51877, 49, 2729, 15478, 54, 14409, 1890, 32, 6769, 1893, 80314, 619] ...`
- tokens: `['OS', 'IR', 'Ãļ', 'AMI', 'ĠM', 'ACH', 'IW', 'AME', ',', 'ĠR', 'AL', 'OM', 'AL', 'I', 'ĠA', 'âĢĻ', 'L', 'Ãį', 'G', 'UE', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠGU', 'W', 'Ãį', 'R', 'AME', 'ĠSU', 'W', 'AW', 'AG', 'A', 'ĠAM', 'PI', 'KI', 'ĠJ'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…`

**Kimi K2.6** — 52 tokens, round-trip ✅
- ids: `[4110, 3708, 114739, 111333, 456, 14584, 73470, 4514, 11, 541, 1334, 2927, 96863, 401, 553, 43, 123744, 38, 3887, 28419, 6572, 3891, 1883, 1584, 2563, 67217, 54, 123744, 49, 4514, 83107, 54, 16763, 2794, 32, 14595, 2706, 78489, 901, 94622] ...`
- tokens: `['OS', 'IR', 'Ãļ', 'AMI', 'ĠM', 'ACH', 'IW', 'AME', ',', 'ĠR', 'AL', 'OM', 'ALI', 'ĠA', 'âĢĻ', 'L', 'Ãį', 'G', 'UE', 'ĠAF', 'ROM', 'EX', 'IC', 'AN', 'AS', 'ĠGU', 'W', 'Ãį', 'R', 'AME', 'ĠSU', 'W', 'AW', 'AG', 'A', 'ĠAM', 'PI', 'KI', 'ĠJ', 'ENA'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…`

**NLLB-200** — 52 tokens, round-trip ❌
- ids: `[32112, 19477, 250039, 217267, 151070, 74724, 248254, 145280, 248079, 250, 7830, 13646, 84313, 70, 3, 248185, 249957, 248222, 8749, 70, 51223, 13646, 79715, 12612, 3464, 7846, 155675, 248254, 249957, 248226, 145280, 50656, 29590, 29590, 24548, 70, 30862, 197612, 156, 124533] ...`
- tokens: `['▁OS', 'IR', 'Ú', 'AMI', '▁MAC', 'HI', 'W', 'AME', ',', '▁R', 'AL', 'OM', 'ALI', '▁A', '<unk>', 'L', 'Í', 'G', 'UE', '▁A', 'FR', 'OM', 'EX', 'IC', 'AN', 'AS', '▁GU', 'W', 'Í', 'R', 'AME', '▁SU', 'WA', 'WA', 'GA', '▁A', 'MP', 'IKI', '▁J', 'ENA'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A<unk>LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ …`

**ByT5 (pure byte-level)** — 111 tokens, round-trip ✅
- ids: `[82, 86, 76, 85, 198, 157, 68, 80, 76, 35, 80, 68, 70, 75, 76, 90, 68, 80, 72, 47, 35, 85, 68, 79, 82, 80, 68, 79, 76, 35, 68, 229, 131, 156, 79, 198, 144, 74, 88, 72] ...`
- tokens: `['O', 'S', 'I', 'R', 'Ã', '\x9a', 'A', 'M', 'I', ' ', 'M', 'A', 'C', 'H', 'I', 'W', 'A', 'M', 'E', ',', ' ', 'R', 'A', 'L', 'O', 'M', 'A', 'L', 'I', ' ', 'A', 'â', '\x80', '\x99', 'L', 'Ã', '\x8d', 'G', 'U', 'E'] ...`
- decoded: `OSIRÚAMI MACHIWAME, RALOMALI A’LÍGUE AFROMEXICANAS GUWÍRAME SUWAWAGA AMPIKI JENA EPERÉLI, A LOÉ NAWÍ…`

---
### tsz — P’urhe, P’urhépecha

**Source text (first 100 chars):**
> Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …

**Tachiwin (ours)** — 34 tokens, round-trip ✅
- ids: `[1820, 59854, 36592, 3071, 1084, 8861, 3964, 558, 2250, 750, 903, 1521, 9654, 4231, 672, 5273, 1012, 3836, 1443, 368, 9304, 13644, 1836, 2164, 596, 1443, 298, 12435, 1230, 24885, 5515, 355, 31240, 1506]`
- tokens: `['Ar', 'hints', 'kwaĠ', '65', '.ĠC', 'ongres', 'oĠw', 'en', 'aat', 'iĠt', 'Ã¡n', 'kw', 'arh', 'inh', 'ant', 'âĢĻan', 'iĠm', 'Ã¡nt', 'aniĠ', 'w', 'Ã©x', 'urh', 'iniĠ', 'inch', 'am', 'aniĠ', '1', 'Âº', '.ĠS', 'epti', 'embreĠ', 'j', 'impoĠ', 'âĢ¦']`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …`

**GPT-2** — 46 tokens, round-trip ✅
- ids: `[3163, 71, 600, 8135, 10247, 6135, 13, 2908, 411, 78, 266, 8107, 7246, 256, 21162, 74, 5767, 20079, 71, 415, 447, 247, 3216, 285, 6557, 429, 3216, 266, 2634, 87, 333, 71, 5362, 11111, 321, 3216, 352, 36165, 13, 2362] ...`
- tokens: `['Ar', 'h', 'int', 'sk', 'wa', 'Ġ65', '.', 'ĠCong', 'res', 'o', 'Ġw', 'ena', 'ati', 'Ġt', 'Ã¡n', 'k', 'war', 'hin', 'h', 'ant', 'âĢ', 'Ļ', 'ani', 'Ġm', 'Ã¡', 'nt', 'ani', 'Ġw', 'Ã©', 'x', 'ur', 'h', 'ini', 'Ġinch', 'am', 'ani', 'Ġ1', 'Âº', '.', 'ĠSept'] ...`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 42 tokens, round-trip ✅
- ids: `[7098, 47225, 4991, 10196, 220, 2397, 13, 7409, 50864, 289, 7304, 9491, 259, 11644, 74, 11710, 71, 21538, 519, 529, 5676, 29830, 406, 5676, 289, 978, 87, 324, 71, 6729, 17560, 309, 5676, 220, 16, 29300, 13, 5488, 54571, 96544] ...`
- tokens: `['Ar', 'hint', 'sk', 'wa', ' ', '65', '.', ' Cong', 'reso', ' w', 'ena', 'ati', ' t', 'án', 'k', 'war', 'h', 'inh', 'ant', '’', 'ani', ' má', 'nt', 'ani', ' w', 'é', 'x', 'ur', 'h', 'ini', ' inch', 'am', 'ani', ' ', '1', 'º', '.', ' Sept', 'iembre', ' jim'] ...`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …`

**GPT-4o / GPT-5.x (o200k_base)** — 38 tokens, round-trip ✅
- ids: `[2326, 86126, 3817, 1708, 220, 3898, 13, 78086, 48253, 3009, 260, 3712, 74, 9126, 71, 12924, 493, 438, 3048, 8799, 578, 3048, 286, 377, 87, 330, 118663, 23594, 101200, 220, 16, 11006, 13, 29309, 26780, 65253, 2519, 3762]`
- tokens: `['Ar', 'hint', 'sk', 'wa', ' ', '65', '.', ' Congreso', ' wena', 'ati', ' t', 'án', 'k', 'war', 'h', 'inh', 'ant', '’', 'ani', ' má', 'nt', 'ani', ' w', 'é', 'x', 'ur', 'hini', ' inch', 'amani', ' ', '1', 'º', '.', ' Sept', 'iembre', ' jim', 'po', ' …']`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[2023, 45581, 2592, 3886, 236743, 236825, 236810, 236761, 97033, 515, 3320, 1625, 170421, 236767, 8281, 236754, 9022, 638, 236858, 3236, 9102, 666, 3236, 515, 236859, 236781, 556, 236754, 2818, 13866, 192695, 236743, 236770, 238552, 236761, 5110, 29490, 86462, 2661, 7881]`
- tokens: `['Ar', 'hint', 'sk', 'wa', '▁', '6', '5', '.', '▁Congreso', '▁w', 'ena', 'ati', '▁tán', 'k', 'war', 'h', 'inh', 'ant', '’', 'ani', '▁má', 'nt', 'ani', '▁w', 'é', 'x', 'ur', 'h', 'ini', '▁inch', 'amani', '▁', '1', 'º', '.', '▁Sept', 'iembre', '▁jim', 'po', '▁…']`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …`

**Meta Muse Glimmer** — 39 tokens, round-trip ✅
- ids: `[1507, 76562, 2076, 2945, 220, 3195, 26, 60152, 306, 3473, 3426, 94795, 87, 9910, 84, 4727, 503, 524, 4086, 287, 53547, 4086, 306, 397, 100, 314, 119395, 16677, 316, 4086, 220, 29, 7735, 26, 37336, 25064, 87942, 1845, 4410]`
- tokens: `['Ar', 'hint', 'sk', 'wa', 'Ġ', '65', '.', 'ĠCongreso', 'Ġw', 'ena', 'ati', 'ĠtÃ¡n', 'k', 'war', 'h', 'inh', 'ant', 'âĢĻ', 'ani', 'Ġm', 'Ã¡nt', 'ani', 'Ġw', 'Ã©', 'x', 'ur', 'hini', 'Ġinch', 'am', 'ani', 'Ġ', '1', 'Âº', '.', 'ĠSept', 'iembre', 'Ġjim', 'po', 'ĠâĢ¦']`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …`

**Mistral Large 3** — 40 tokens, round-trip ❌
- ids: `[2995, 1104, 1594, 2728, 4761, 1054, 1053, 4358, 1706, 1770, 1392, 3414, 1269, 1276, 1225, 128505, 11225, 1104, 10022, 1450, 12129, 1225, 1684, 6724, 1119, 1233, 1120, 1328, 1104, 3598, 66052, 1325, 6724, 1049, 1186, 24196, 1515, 11734, 93153, 2531]`
- tokens: `['Ar', 'h', 'int', 'sk', 'wa', '6', '5', '.C', 'ong', 'res', 'ow', 'ena', 'at', 'it', 'á', 'nk', 'war', 'h', 'inh', 'ant', 'anim', 'á', 'nt', 'ani', 'w', 'é', 'x', 'ur', 'h', 'ini', 'inch', 'am', 'ani', '1', 'º', '.Se', 'pt', 'iembre', 'jim', 'po']`
- decoded: `Arhintskwa65.Congresowenaatitánkwarhinhantanimántaniwéxurhiniinchamani1º.Septiembrejimpo`

**Qwen3.8** — 38 tokens, round-trip ✅
- ids: `[6737, 44586, 4729, 9696, 220, 21, 20, 13, 182338, 288, 6933, 9031, 177946, 74, 11126, 71, 20231, 505, 515, 5385, 27789, 398, 5385, 288, 933, 87, 322, 218733, 16618, 223616, 220, 16, 27284, 13, 231855, 92145, 5200, 4444]`
- tokens: `['Ar', 'hint', 'sk', 'wa', 'Ġ', '6', '5', '.', 'ĠCongreso', 'Ġw', 'ena', 'ati', 'ĠtÃ¡n', 'k', 'war', 'h', 'inh', 'ant', 'âĢĻ', 'ani', 'ĠmÃ¡', 'nt', 'ani', 'Ġw', 'Ã©', 'x', 'ur', 'hini', 'Ġinch', 'amani', 'Ġ', '1', 'Âº', '.', 'ĠSeptiembre', 'Ġjim', 'po', 'ĠâĢ¦']`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …`

**DeepSeek-V4-Flash** — 43 tokens, round-trip ✅
- ids: `[3239, 74, 650, 4056, 5946, 223, 2738, 16, 8315, 64892, 281, 6848, 6746, 259, 6339, 77, 14710, 74, 14593, 479, 442, 6498, 21934, 533, 6498, 281, 619, 90, 346, 74, 4981, 16086, 356, 6498, 223, 19, 22186, 16, 26016, 56751] ...`
- tokens: `['Ar', 'h', 'int', 'sk', 'wa', 'Ġ', '65', '.', 'ĠCong', 'reso', 'Ġw', 'ena', 'ati', 'Ġt', 'Ã¡n', 'k', 'war', 'h', 'inh', 'ant', 'âĢĻ', 'ani', 'ĠmÃ¡', 'nt', 'ani', 'Ġw', 'Ã©', 'x', 'ur', 'h', 'ini', 'Ġinch', 'am', 'ani', 'Ġ', '1', 'Âº', '.', 'ĠSept', 'iembre'] ...`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …`

**GLM-5.2** — 41 tokens, round-trip ✅
- ids: `[6953, 45846, 4886, 9986, 220, 101411, 13, 142228, 289, 7157, 9304, 259, 11385, 74, 11450, 71, 20822, 517, 527, 5559, 28627, 406, 5559, 289, 963, 87, 324, 71, 6591, 17103, 309, 5559, 220, 16, 28103, 13, 5375, 53115, 94640, 5368] ...`
- tokens: `['Ar', 'hint', 'sk', 'wa', 'Ġ', '65', '.', 'ĠCongreso', 'Ġw', 'ena', 'ati', 'Ġt', 'Ã¡n', 'k', 'war', 'h', 'inh', 'ant', 'âĢĻ', 'ani', 'ĠmÃ¡', 'nt', 'ani', 'Ġw', 'Ã©', 'x', 'ur', 'h', 'ini', 'Ġinch', 'am', 'ani', 'Ġ', '1', 'Âº', '.', 'ĠSept', 'iembre', 'Ġjim', 'po'] ...`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[3426, 68199, 5289, 14305, 220, 4268, 13, 13764, 152657, 284, 12759, 13084, 258, 17352, 74, 22583, 71, 46260, 632, 553, 12098, 44385, 490, 12098, 284, 1941, 87, 355, 71, 6978, 20874, 336, 12098, 220, 16, 57213, 13, 8999, 124584, 712] ...`
- tokens: `['Ar', 'hint', 'sk', 'wa', 'Ġ', '65', '.', 'ĠCong', 'reso', 'Ġw', 'ena', 'ati', 'Ġt', 'Ã¡n', 'k', 'war', 'h', 'inh', 'ant', 'âĢĻ', 'ani', 'ĠmÃ¡', 'nt', 'ani', 'Ġw', 'Ã©', 'x', 'ur', 'h', 'ini', 'Ġinch', 'am', 'ani', 'Ġ', '1', 'Âº', '.', 'ĠSept', 'iembre', 'Ġj'] ...`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …`

**NLLB-200** — 33 tokens, round-trip ❌
- ids: `[1268, 109371, 11703, 192226, 40142, 94494, 9782, 244, 38029, 248071, 1847, 2046, 176358, 3, 270, 6, 67131, 270, 52946, 248153, 59, 22936, 84496, 29313, 94, 248064, 248075, 975, 25331, 13888, 17230, 449, 622]`
- tokens: `['▁Ar', 'hints', 'kwa', '▁65.', '▁Cong', 'reso', '▁wena', 'ati', '▁tán', 'k', 'war', 'hin', 'hant', '<unk>', 'ani', '▁m', 'ánt', 'ani', '▁wé', 'x', 'ur', 'hini', '▁inch', 'amani', '▁1', 'o', '.', '▁Se', 'pti', 'embre', '▁jim', 'po', '▁...']`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant<unk>ani mántani wéxurhini inchamani 1o. Septiembre ji…`

**ByT5 (pure byte-level)** — 109 tokens, round-trip ✅
- ids: `[68, 117, 107, 108, 113, 119, 118, 110, 122, 100, 35, 57, 56, 49, 35, 70, 114, 113, 106, 117, 104, 118, 114, 35, 122, 104, 113, 100, 100, 119, 108, 35, 119, 198, 164, 113, 110, 122, 100, 117] ...`
- tokens: `['A', 'r', 'h', 'i', 'n', 't', 's', 'k', 'w', 'a', ' ', '6', '5', '.', ' ', 'C', 'o', 'n', 'g', 'r', 'e', 's', 'o', ' ', 'w', 'e', 'n', 'a', 'a', 't', 'i', ' ', 't', 'Ã', '¡', 'n', 'k', 'w', 'a', 'r'] ...`
- decoded: `Arhintskwa 65. Congreso wenaati tánkwarhinhant’ani mántani wéxurhini inchamani 1º. Septiembre jimpo …`

---
### tee — Lhima'alh'ama'

**Source text (first 100 chars):**
> ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…

**Tachiwin (ours)** — 29 tokens, round-trip ✅
- ids: `[819, 17576, 3988, 52062, 1049, 2279, 21028, 20291, 952, 1076, 598, 4735, 798, 15827, 21028, 6230, 554, 22753, 1800, 9457, 724, 798, 13960, 4232, 1957, 620, 50470, 358, 1506]`
- tokens: `['niĠ', 'amach', "a'anĠ", 'aniĠch', 'ayĠ', 'kat', 'anab', 'iĠtach', 'uĠt', 'alh', 'il', 'anit', 'ach', 'ĠniĠt', 'anab', 'iĠju', 'Ġt', 'aĠtuk', 'anch', 'Ġtam', 'int', 'ach', 'a.ĠX', 'IV', '.ĠK', "a'", 'asak', 'm', 'âĢ¦']`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

**GPT-2** — 39 tokens, round-trip ✅
- ids: `[8461, 716, 34518, 6, 272, 281, 72, 442, 323, 479, 39036, 17914, 256, 32323, 3305, 71, 38239, 270, 620, 37628, 25706, 17914, 7544, 20486, 256, 2724, 3702, 21885, 600, 34518, 13, 42667, 13, 11611, 6, 292, 461, 76, 1399]`
- tokens: `['ni', 'Ġam', 'acha', "'", 'an', 'Ġan', 'i', 'Ġch', 'ay', 'Ġk', 'atan', 'abi', 'Ġt', 'achu', 'Ġtal', 'h', 'ilan', 'it', 'ach', 'Ġni', 'Ġtan', 'abi', 'Ġju', 'Ġta', 'Ġt', 'uk', 'anch', 'Ġtam', 'int', 'acha', '.', 'ĠXIV', '.', 'ĠKa', "'", 'as', 'ak', 'm', 'âĢ¦']`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 37 tokens, round-trip ✅
- ids: `[7907, 1097, 52676, 62595, 53088, 523, 352, 597, 16623, 26140, 259, 66018, 8374, 76423, 276, 275, 613, 13080, 14531, 26140, 10479, 9637, 259, 3178, 3581, 26555, 396, 52676, 13, 94515, 13, 23109, 6, 300, 587, 76, 1981]`
- tokens: `['ni', ' am', 'acha', "'an", ' ani', ' ch', 'ay', ' k', 'atan', 'abi', ' t', 'achu', ' tal', 'hil', 'an', 'it', 'ach', ' ni', ' tan', 'abi', ' ju', ' ta', ' t', 'uk', 'anch', ' tam', 'int', 'acha', '.', ' XIV', '.', ' Ka', "'", 'as', 'ak', 'm', '…']`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

**GPT-4o / GPT-5.x (o200k_base)** — 35 tokens, round-trip ✅
- ids: `[1906, 939, 20564, 37751, 31096, 549, 356, 372, 8294, 13177, 260, 87030, 4858, 71, 25680, 278, 678, 2565, 8323, 13177, 6522, 2868, 41152, 4953, 10663, 491, 20564, 13, 102623, 13, 14234, 73430, 422, 76, 1131]`
- tokens: `['ni', ' am', 'acha', "'an", ' ani', ' ch', 'ay', ' k', 'atan', 'abi', ' t', 'achu', ' tal', 'h', 'ilan', 'it', 'ach', ' ni', ' tan', 'abi', ' ju', ' ta', ' tuk', 'anch', ' tam', 'int', 'acha', '.', ' XIV', '.', ' Ka', "'as", 'ak', 'm', '…']`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

**Gemma 4** — 35 tokens, round-trip ✅
- ids: `[3598, 1006, 30763, 236789, 508, 34620, 227580, 620, 8592, 15922, 494, 86538, 5883, 236754, 23955, 509, 813, 4962, 8614, 15922, 6496, 5787, 66859, 4316, 11583, 720, 30763, 236761, 51649, 236761, 13581, 236789, 161299, 236757, 237064]`
- tokens: `['ni', '▁am', 'acha', "'", 'an', '▁ani', '▁chay', '▁k', 'atan', 'abi', '▁t', 'achu', '▁tal', 'h', 'ilan', 'it', 'ach', '▁ni', '▁tan', 'abi', '▁ju', '▁ta', '▁tuk', 'anch', '▁tam', 'int', 'acha', '.', '▁XIV', '.', '▁Ka', "'", 'asak', 'm', '…']`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

**Meta Muse Glimmer** — 34 tokens, round-trip ✅
- ids: `[1690, 1045, 32767, 55699, 19788, 198355, 383, 6009, 18133, 105260, 97, 7077, 84, 17817, 283, 680, 5737, 8294, 18133, 6604, 4832, 60880, 6191, 13912, 490, 32767, 26, 74261, 26, 18562, 110890, 447, 89, 1456]`
- tokens: `['ni', 'Ġam', 'acha', "'an", 'Ġani', 'Ġchay', 'Ġk', 'atan', 'abi', 'Ġtach', 'u', 'Ġtal', 'h', 'ilan', 'it', 'ach', 'Ġni', 'Ġtan', 'abi', 'Ġju', 'Ġta', 'Ġtuk', 'anch', 'Ġtam', 'int', 'acha', '.', 'ĠXIV', '.', 'ĠKa', "'as", 'ak', 'm', 'âĢ¦']`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

**Mistral Large 3** — 33 tokens, round-trip ❌
- ids: `[2729, 1325, 34495, 1039, 22900, 1521, 1417, 73585, 1401, 1276, 1664, 1341, 59701, 35567, 1276, 1664, 1110, 25580, 1401, 2043, 25984, 15535, 5223, 1325, 1594, 34495, 23059, 6217, 20231, 1097, 62753, 1489, 1109]`
- tokens: `['ni', 'am', 'acha', "'", 'anan', 'ich', 'ay', 'katan', 'ab', 'it', 'ach', 'ut', 'alh', 'ilan', 'it', 'ach', 'n', 'itan', 'ab', 'ij', 'utat', 'ukan', 'cht', 'am', 'int', 'acha', '.X', 'IV', '.K', 'a', "'as", 'ak', 'm']`
- decoded: `niamacha'ananichaykatanabitachutalhilanitachnitanabijutatukanchtamintacha.XIV.Ka'asakm`

**Qwen3.8** — 34 tokens, round-trip ✅
- ids: `[7505, 1044, 49837, 59421, 50241, 208061, 580, 15747, 24289, 259, 62722, 7953, 72755, 222107, 595, 12421, 13791, 24289, 9961, 9171, 161705, 3383, 24666, 390, 49837, 13, 90197, 13, 21617, 6, 299, 570, 76, 1873]`
- tokens: `['ni', 'Ġam', 'acha', "'an", 'Ġani', 'Ġchay', 'Ġk', 'atan', 'abi', 'Ġt', 'achu', 'Ġtal', 'hil', 'anit', 'ach', 'Ġni', 'Ġtan', 'abi', 'Ġju', 'Ġta', 'Ġtuk', 'anch', 'Ġtam', 'int', 'acha', '.', 'ĠXIV', '.', 'ĠKa', "'", 'as', 'ak', 'm', 'âĢ¦']`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

**DeepSeek-V4-Flash** — 38 tokens, round-trip ✅
- ids: `[5787, 1030, 59914, 47533, 57925, 537, 386, 473, 10024, 31250, 259, 756, 87, 6577, 74, 22590, 279, 756, 6157, 13152, 31250, 9810, 7875, 259, 14137, 348, 27902, 650, 59914, 16, 59530, 16, 19622, 9, 306, 480, 79, 1248]`
- tokens: `['ni', 'Ġam', 'acha', "'an", 'Ġani', 'Ġch', 'ay', 'Ġk', 'atan', 'abi', 'Ġt', 'ach', 'u', 'Ġtal', 'h', 'ilan', 'it', 'ach', 'Ġni', 'Ġtan', 'abi', 'Ġju', 'Ġta', 'Ġt', 'ukan', 'ch', 'Ġtam', 'int', 'acha', '.', 'ĠXIV', '.', 'ĠKa', "'", 'as', 'ak', 'm', 'âĢ¦']`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

**GLM-5.2** — 37 tokens, round-trip ✅
- ids: `[7751, 1079, 51236, 61063, 51647, 521, 352, 595, 16211, 25007, 259, 64444, 8209, 74728, 276, 275, 610, 12782, 14188, 25007, 10262, 9446, 259, 3101, 3497, 25398, 396, 51236, 13, 92632, 13, 22252, 6, 300, 585, 76, 1940]`
- tokens: `['ni', 'Ġam', 'acha', "'an", 'Ġani', 'Ġch', 'ay', 'Ġk', 'atan', 'abi', 'Ġt', 'achu', 'Ġtal', 'hil', 'an', 'it', 'ach', 'Ġni', 'Ġtan', 'abi', 'Ġju', 'Ġta', 'Ġt', 'uk', 'anch', 'Ġtam', 'int', 'acha', '.', 'ĠXIV', '.', 'ĠKa', "'", 'as', 'ak', 'm', 'âĢ¦']`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

**Kimi K2.6** — 37 tokens, round-trip ✅
- ids: `[8746, 1491, 54601, 95772, 127228, 650, 385, 718, 15114, 22499, 149570, 84, 10413, 71, 66180, 277, 959, 13126, 23686, 22499, 14592, 17653, 258, 4756, 5692, 39740, 590, 54601, 13, 131249, 13, 37808, 6, 314, 732, 76, 4635]`
- tokens: `['ni', 'Ġam', 'acha', "'an", 'Ġani', 'Ġch', 'ay', 'Ġk', 'atan', 'abi', 'Ġtach', 'u', 'Ġtal', 'h', 'ilan', 'it', 'ach', 'Ġni', 'Ġtan', 'abi', 'Ġju', 'Ġta', 'Ġt', 'uk', 'anch', 'Ġtam', 'int', 'acha', '.', 'ĠXIV', '.', 'ĠKa', "'", 'as', 'ak', 'm', 'âĢ¦']`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

**NLLB-200** — 36 tokens, round-trip ❌
- ids: `[158, 1741, 896, 248116, 4, 3183, 10933, 1174, 125, 181, 133, 3469, 801, 5660, 4, 345, 65, 158, 11377, 181, 1185, 133, 7, 1861, 65, 1622, 3375, 896, 248075, 106443, 248075, 1004, 248116, 44396, 248070, 284]`
- tokens: `['▁ni', '▁ama', 'cha', "'", 'an', '▁ani', '▁chay', '▁kat', 'ana', 'bi', '▁ta', 'chu', '▁tal', 'hil', 'an', 'ita', 'ch', '▁ni', '▁tana', 'bi', '▁ju', '▁ta', '▁t', 'ukan', 'ch', '▁tam', 'inta', 'cha', '.', '▁XIV', '.', '▁Ka', "'", 'asak', 'm', '...']`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[113, 108, 35, 100, 112, 100, 102, 107, 100, 42, 100, 113, 35, 100, 113, 108, 35, 102, 107, 100, 124, 35, 110, 100, 119, 100, 113, 100, 101, 108, 35, 119, 100, 102, 107, 120, 35, 119, 100, 111] ...`
- tokens: `['n', 'i', ' ', 'a', 'm', 'a', 'c', 'h', 'a', "'", 'a', 'n', ' ', 'a', 'n', 'i', ' ', 'c', 'h', 'a', 'y', ' ', 'k', 'a', 't', 'a', 'n', 'a', 'b', 'i', ' ', 't', 'a', 'c', 'h', 'u', ' ', 't', 'a', 'l'] ...`
- decoded: `ni amacha'an ani chay katanabi tachu talhilanitach ni tanabi ju ta tukanch tamintacha. XIV. Ka'asakm…`

---
### tpp — Lhichiwin

**Source text (first 100 chars):**
> VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…

**Tachiwin (ours)** — 26 tokens, round-trip ✅
- ids: `[14979, 1957, 42017, 4877, 1814, 39493, 14174, 10707, 1146, 17767, 8290, 606, 7646, 2237, 1771, 2295, 15391, 1441, 1103, 4808, 10414, 12552, 24266, 2428, 573, 1506]`
- tokens: `['VII', '.ĠK', 'alaksak', 'kal', 'hiÌ±', ',ĠyuĠ', 'pulak', 'chib', 'inĠt', "a'anĠt", "a'al", 'inĠ', 'lapanak', 'aÌ±Ġk', 'ilh', 'pat', 'anin', ',Ġy', 'uĠk', 'atat', 'apats', 'alhiÌ±', 'Ġlak', 'apu', 'la', 'âĢ¦']`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

**GPT-2** — 51 tokens, round-trip ✅
- ids: `[45529, 13, 12612, 4730, 461, 74, 282, 5303, 136, 109, 11, 331, 84, 17472, 461, 354, 571, 259, 20486, 6, 272, 20486, 6, 14414, 300, 2674, 8130, 136, 109, 8769, 71, 8071, 272, 259, 11, 331, 84, 479, 265, 265] ...`
- tokens: `['VII', '.', 'ĠKal', 'aks', 'ak', 'k', 'al', 'hi', 'Ì', '±', ',', 'Ġy', 'u', 'Ġpul', 'ak', 'ch', 'ib', 'in', 'Ġta', "'", 'an', 'Ġta', "'", 'alin', 'Ġl', 'apan', 'aka', 'Ì', '±', 'Ġkil', 'h', 'pat', 'an', 'in', ',', 'Ġy', 'u', 'Ġk', 'at', 'at'] ...`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 48 tokens, round-trip ✅
- ids: `[53, 5660, 13, 27930, 10011, 31141, 278, 6151, 136, 109, 11, 379, 84, 7893, 587, 331, 581, 258, 9637, 62595, 9637, 6, 36207, 326, 5472, 13637, 136, 109, 15395, 71, 4781, 276, 258, 11, 379, 84, 45356, 266, 391, 1900] ...`
- tokens: `['V', 'II', '.', ' Kal', 'aks', 'akk', 'al', 'hi', '�', '�', ',', ' y', 'u', ' pul', 'ak', 'ch', 'ib', 'in', ' ta', "'an", ' ta', "'", 'alin', ' l', 'apan', 'aka', '�', '�', ' kil', 'h', 'pat', 'an', 'in', ',', ' y', 'u', ' kat', 'at', 'ap', 'ats'] ...`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

**GPT-4o / GPT-5.x (o200k_base)** — 43 tokens, round-trip ✅
- ids: `[151886, 13, 22187, 7554, 9019, 280, 3686, 136, 109, 11, 27895, 8778, 422, 332, 526, 258, 2868, 37751, 2868, 6, 34019, 305, 7198, 3578, 136, 109, 11810, 45478, 8294, 258, 11, 27895, 9015, 174064, 1838, 280, 3686, 136, 109, 20309] ...`
- tokens: `['VII', '.', ' Kal', 'aks', 'akk', 'al', 'hi', '�', '�', ',', ' yu', ' pul', 'ak', 'ch', 'ib', 'in', ' ta', "'an", ' ta', "'", 'alin', ' l', 'apan', 'aka', '�', '�', ' kil', 'hp', 'atan', 'in', ',', ' yu', ' kat', 'atap', 'ats', 'al', 'hi', '�', '�', ' lak'] ...`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[49386, 236761, 16494, 5896, 13206, 514, 2202, 244289, 236764, 49605, 5372, 628, 574, 173652, 5787, 236789, 508, 5787, 236789, 27609, 537, 4444, 6238, 244289, 9727, 236754, 3164, 112298, 236764, 49605, 12189, 86339, 2139, 514, 2202, 244289, 39030, 670, 2903, 237064]`
- tokens: `['VII', '.', '▁Kal', 'aks', 'akk', 'al', 'hi', '̱', ',', '▁yu', '▁pul', 'ak', 'ch', 'ibin', '▁ta', "'", 'an', '▁ta', "'", 'alin', '▁l', 'apan', 'aka', '̱', '▁kil', 'h', 'pat', 'anin', ',', '▁yu', '▁kat', 'atap', 'ats', 'al', 'hi', '̱', '▁lak', 'ap', 'ula', '…']`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

**Meta Muse Glimmer** — 43 tokens, round-trip ✅
- ids: `[83015, 26, 17807, 7005, 447, 16912, 5703, 147, 122, 24, 52325, 7562, 447, 334, 134146, 4832, 55699, 4832, 19, 32306, 311, 6842, 8187, 147, 122, 5540, 84, 4478, 99942, 24, 52325, 12608, 265, 425, 2574, 278, 5703, 147, 122, 37304] ...`
- tokens: `['VII', '.', 'ĠKal', 'aks', 'ak', 'kal', 'hi', 'Ì', '±', ',', 'Ġyu', 'Ġpul', 'ak', 'ch', 'ibin', 'Ġta', "'an", 'Ġta', "'", 'alin', 'Ġl', 'apan', 'aka', 'Ì', '±', 'Ġkil', 'h', 'pat', 'anin', ',', 'Ġyu', 'Ġkat', 'at', 'ap', 'ats', 'al', 'hi', 'Ì', '±', 'Ġlak'] ...`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

**Mistral Large 3** — 36 tokens, round-trip ❌
- ids: `[56679, 20231, 1279, 8571, 1489, 26037, 8101, 15277, 1982, 1366, 1489, 1331, 1612, 15321, 1039, 6210, 14884, 1259, 1108, 5668, 1489, 1489, 49336, 6118, 1271, 1259, 15277, 2699, 67379, 1466, 2476, 1279, 52509, 1489, 1466, 4427]`
- tokens: `['VII', '.K', 'al', 'aks', 'ak', 'kal', 'hi', ',y', 'up', 'ul', 'ak', 'ch', 'ib', 'inta', "'", 'anta', "'al", 'in', 'l', 'apan', 'ak', 'ak', 'ilh', 'pat', 'an', 'in', ',y', 'uk', 'atat', 'ap', 'ats', 'al', 'hil', 'ak', 'ap', 'ula']`
- decoded: `VII.Kalaksakkalhi,yupulakchibinta'anta'alinlapanakakilhpatanin,yukatatapatsalhilakapula`

**Qwen3.8** — 46 tokens, round-trip ✅
- ids: `[231194, 13, 25974, 9518, 29057, 278, 5834, 136, 109, 11, 374, 84, 7491, 570, 329, 564, 258, 9171, 59421, 9171, 6, 33945, 324, 5191, 12949, 136, 109, 14609, 71, 4524, 276, 258, 11, 374, 84, 42786, 226395, 1798, 278, 5834] ...`
- tokens: `['VII', '.', 'ĠKal', 'aks', 'akk', 'al', 'hi', 'Ì', '±', ',', 'Ġy', 'u', 'Ġpul', 'ak', 'ch', 'ib', 'in', 'Ġta', "'an", 'Ġta', "'", 'alin', 'Ġl', 'apan', 'aka', 'Ì', '±', 'Ġkil', 'h', 'pat', 'an', 'in', ',', 'Ġy', 'u', 'Ġkat', 'atap', 'ats', 'al', 'hi'] ...`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[70000, 16, 20883, 9216, 480, 34112, 6366, 139, 112, 14, 103592, 8430, 480, 348, 686, 261, 7875, 47533, 7875, 9, 31423, 314, 5346, 10118, 139, 112, 7106, 74, 6060, 125749, 14, 103592, 41022, 268, 630, 2760, 282, 6366, 139, 112] ...`
- tokens: `['VII', '.', 'ĠKal', 'aks', 'ak', 'kal', 'hi', 'Ì', '±', ',', 'Ġyu', 'Ġpul', 'ak', 'ch', 'ib', 'in', 'Ġta', "'an", 'Ġta', "'", 'alin', 'Ġl', 'apan', 'aka', 'Ì', '±', 'Ġkil', 'h', 'pat', 'anin', ',', 'Ġyu', 'Ġkat', 'at', 'ap', 'ats', 'al', 'hi', 'Ì', '±'] ...`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

**GLM-5.2** — 45 tokens, round-trip ✅
- ids: `[53, 5543, 13, 26746, 9805, 29924, 278, 6023, 151505, 11, 379, 84, 7737, 585, 331, 579, 258, 9446, 61063, 9446, 6, 34933, 326, 5359, 13326, 151505, 15033, 71, 4676, 276, 258, 11, 379, 84, 44000, 266, 391, 1862, 278, 6023] ...`
- tokens: `['V', 'II', '.', 'ĠKal', 'aks', 'akk', 'al', 'hi', 'Ì±', ',', 'Ġy', 'u', 'Ġpul', 'ak', 'ch', 'ib', 'in', 'Ġta', "'an", 'Ġta', "'", 'alin', 'Ġl', 'apan', 'aka', 'Ì±', 'Ġkil', 'h', 'pat', 'an', 'in', ',', 'Ġy', 'u', 'Ġkat', 'at', 'ap', 'ats', 'al', 'hi'] ...`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

**Kimi K2.6** — 47 tokens, round-trip ✅
- ids: `[53, 8104, 13, 32004, 14437, 732, 36977, 9663, 136, 109, 11, 364, 84, 12863, 732, 409, 782, 259, 17653, 95772, 17653, 6, 61691, 340, 9091, 16528, 136, 109, 16119, 7378, 15114, 259, 11, 364, 84, 48753, 266, 447, 2632, 283] ...`
- tokens: `['V', 'II', '.', 'ĠKal', 'aks', 'ak', 'kal', 'hi', 'Ì', '±', ',', 'Ġy', 'u', 'Ġpul', 'ak', 'ch', 'ib', 'in', 'Ġta', "'an", 'Ġta', "'", 'alin', 'Ġl', 'apan', 'aka', 'Ì', '±', 'Ġkil', 'hp', 'atan', 'in', ',', 'Ġy', 'u', 'Ġkat', 'at', 'ap', 'ats', 'al'] ...`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

**NLLB-200** — 37 tokens, round-trip ❌
- ids: `[56072, 248075, 21588, 1134, 31, 5301, 143, 249052, 248079, 2751, 51608, 156087, 12, 133, 248116, 4, 133, 248116, 8492, 218362, 185, 249052, 5291, 248074, 60776, 12, 248079, 2751, 1174, 39826, 1092, 41, 143, 249052, 4732, 135686, 284]`
- tokens: `['▁VII', '.', '▁Kala', 'ks', 'ak', 'kal', 'hi', '̱', ',', '▁yu', '▁pulak', 'chib', 'in', '▁ta', "'", 'an', '▁ta', "'", 'alin', '▁lapan', 'aka', '̱', '▁kil', 'h', 'patan', 'in', ',', '▁yu', '▁kat', 'atap', 'ats', 'al', 'hi', '̱', '▁lak', 'apula', '...']`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

**ByT5 (pure byte-level)** — 106 tokens, round-trip ✅
- ids: `[89, 76, 76, 49, 35, 78, 100, 111, 100, 110, 118, 100, 110, 110, 100, 111, 107, 108, 207, 180, 47, 35, 124, 120, 35, 115, 120, 111, 100, 110, 102, 107, 108, 101, 108, 113, 35, 119, 100, 42] ...`
- tokens: `['V', 'I', 'I', '.', ' ', 'K', 'a', 'l', 'a', 'k', 's', 'a', 'k', 'k', 'a', 'l', 'h', 'i', 'Ì', '±', ',', ' ', 'y', 'u', ' ', 'p', 'u', 'l', 'a', 'k', 'c', 'h', 'i', 'b', 'i', 'n', ' ', 't', 'a', "'"] ...`
- decoded: `VII. Kalaksakkalhi̱, yu pulakchibin ta'an ta'alin lapanaka̱ kilhpatanin, yu katatapatsalhi̱ lakapula…`

---
### ntp — Oodamicʌdʌ

**Source text (first 100 chars):**
> Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…

**Tachiwin (ours)** — 36 tokens, round-trip ✅
- ids: `[320, 2122, 731, 4924, 58124, 1198, 1357, 3701, 932, 1044, 589, 1437, 2096, 571, 656, 16215, 796, 360, 1537, 4233, 2881, 2796, 3568, 1678, 678, 811, 596, 1561, 558, 16375, 711, 1961, 908, 58942, 601, 1506]`
- tokens: `['G', 'oĠÃ±', 'ok', 'idh', 'akar', 'ru', 'iĠp', 'riv', 'adoĠ', 'og', 'Ã³', 'ba', 'iĠma', 'it', 'hi', 'Ã¯rrÃ¯', 'bi', 'o', 'lab', 'le.', 'goĠ', 'leyĠ', 'san', 'sion', 'and', 'od', 'am', 'oĠp', 'en', 'alment', 'eĠt', 'oma', 'xi', 'ankÃ¯dÃ¯Ġ', 'ac', 'âĢ¦']`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

**GPT-2** — 46 tokens, round-trip ✅
- ids: `[5247, 6184, 109, 482, 312, 43573, 283, 622, 72, 1953, 4533, 267, 70, 10205, 65, 1872, 285, 3921, 72, 26884, 21062, 26884, 65, 1669, 540, 13, 2188, 443, 88, 264, 5487, 392, 375, 18811, 23634, 434, 68, 284, 9806, 666] ...`
- tokens: `['Go', 'ĠÃ', '±', 'ok', 'id', 'hak', 'ar', 'ru', 'i', 'Ġpriv', 'ado', 'Ġo', 'g', 'Ã³', 'b', 'ai', 'Ġm', 'aith', 'i', 'Ã¯', 'rr', 'Ã¯', 'b', 'iol', 'able', '.', 'go', 'Ġle', 'y', 'Ġs', 'ansion', 'and', 'od', 'amo', 'Ġpenal', 'ment', 'e', 'Ġto', 'max', 'ian'] ...`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 41 tokens, round-trip ✅
- ids: `[11087, 1717, 109, 564, 307, 71, 587, 1138, 2005, 6223, 2172, 7500, 1832, 51507, 7643, 411, 72, 38672, 637, 38672, 8385, 337, 481, 18487, 61515, 274, 10722, 438, 347, 21781, 47426, 12826, 311, 2880, 1122, 74, 38672, 67, 38672, 1645] ...`
- tokens: `['Go', ' �', '�', 'ok', 'id', 'h', 'ak', 'arr', 'ui', ' priv', 'ado', ' og', 'ó', 'bai', ' ma', 'ith', 'i', 'ï', 'rr', 'ï', 'bi', 'ol', 'able', '.go', ' ley', ' s', 'ansion', 'and', 'od', 'amo', ' penal', 'mente', ' to', 'max', 'ian', 'k', 'ï', 'd', 'ï', ' ac'] ...`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

**GPT-4o / GPT-5.x (o200k_base)** — 36 tokens, round-trip ✅
- ids: `[11976, 47973, 525, 10661, 422, 1614, 1866, 65959, 2085, 38830, 1361, 831, 40534, 9954, 1006, 9954, 6738, 340, 562, 32812, 27348, 9828, 294, 427, 368, 9812, 24334, 4186, 6784, 45348, 1104, 9954, 67, 9954, 1375, 1131]`
- tokens: `['Go', ' ñ', 'ok', 'idh', 'ak', 'arr', 'ui', ' privado', ' og', 'ób', 'ai', ' ma', 'ithi', 'ï', 'rr', 'ï', 'bi', 'ol', 'able', '.go', ' ley', ' sans', 'ion', 'and', 'od', 'amo', ' penal', 'mente', ' tom', 'axi', 'ank', 'ï', 'd', 'ï', ' ac', '…']`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

**Gemma 4** — 36 tokens, round-trip ✅
- ids: `[5988, 131079, 680, 49209, 26250, 158468, 84268, 4370, 32967, 1389, 3504, 69267, 238527, 10709, 238527, 5353, 551, 742, 236761, 1909, 34307, 7139, 526, 624, 590, 12137, 21979, 4775, 531, 2074, 1037, 236767, 125118, 238527, 1226, 237064]`
- tokens: `['Go', '▁ñ', 'ok', 'idh', 'akar', 'rui', '▁privado', '▁og', 'ób', 'ai', '▁ma', 'ithi', 'ï', 'rr', 'ï', 'bi', 'ol', 'able', '.', 'go', '▁ley', '▁sans', 'ion', 'and', 'od', 'amo', '▁penal', 'mente', '▁to', 'max', 'ian', 'k', 'ïd', 'ï', '▁ac', '…']`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

**Meta Muse Glimmer** — 35 tokens, round-trip ✅
- ids: `[10052, 131440, 599, 30629, 33752, 96722, 74100, 3766, 17233, 1128, 2228, 135403, 14323, 1788, 14323, 7240, 337, 571, 26148, 27162, 11798, 292, 429, 360, 11259, 21324, 3753, 7361, 842, 1032, 87, 183836, 14323, 1364, 1456]`
- tokens: `['Go', 'ĠÃ±', 'ok', 'idh', 'akar', 'rui', 'Ġprivado', 'Ġog', 'Ã³b', 'ai', 'Ġma', 'ithi', 'Ã¯', 'rr', 'Ã¯', 'bi', 'ol', 'able', '.go', 'Ġley', 'Ġsans', 'ion', 'and', 'od', 'amo', 'Ġpenal', 'mente', 'Ġtom', 'ax', 'ian', 'k', 'Ã¯d', 'Ã¯', 'Ġac', 'âĢ¦']`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

**Mistral Large 3** — 40 tokens, round-trip ❌
- ids: `[13937, 1241, 1662, 1327, 1104, 66487, 117267, 49333, 2039, 1500, 1243, 4402, 4191, 1425, 1105, 1239, 108026, 1239, 8283, 1336, 1638, 3596, 2561, 1890, 13081, 1421, 1387, 1325, 7439, 1279, 1476, 1304, 1313, 2753, 1911, 1107, 1239, 1100, 1239, 1413]`
- tokens: `['Go', 'ñ', 'ok', 'id', 'h', 'akar', 'rui', 'priv', 'ado', 'og', 'ó', 'ba', 'ima', 'ith', 'i', 'ï', 'rr', 'ï', 'bi', 'ol', 'able', '.g', 'ole', 'ys', 'ansion', 'and', 'od', 'am', 'open', 'al', 'ment', 'et', 'om', 'ax', 'ian', 'k', 'ï', 'd', 'ï', 'ac']`
- decoded: `Goñokidhakarruiprivadoogóbaimaithiïrrïbiolable.goleysansionandodamopenalmentetomaxiankïdïac`

**Qwen3.8** — 39 tokens, round-trip ✅
- ids: `[10533, 1624, 109, 547, 306, 189439, 1082, 1896, 179209, 7119, 1731, 48711, 7256, 402, 72, 36328, 616, 36328, 7964, 335, 470, 17464, 58378, 274, 10188, 429, 342, 20453, 44782, 12181, 310, 2721, 1068, 74, 36328, 67, 36328, 1557, 1873]`
- tokens: `['Go', 'ĠÃ', '±', 'ok', 'id', 'hak', 'arr', 'ui', 'Ġprivado', 'Ġog', 'Ã³', 'bai', 'Ġma', 'ith', 'i', 'Ã¯', 'rr', 'Ã¯', 'bi', 'ol', 'able', '.go', 'Ġley', 'Ġs', 'ansion', 'and', 'od', 'amo', 'Ġpenal', 'mente', 'Ġto', 'max', 'ian', 'k', 'Ã¯', 'd', 'Ã¯', 'Ġac', 'âĢ¦']`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

**DeepSeek-V4-Flash** — 39 tokens, round-trip ✅
- ids: `[5188, 110007, 633, 329, 74, 57755, 727, 75, 8231, 2807, 6570, 32139, 2238, 5164, 400, 75, 16709, 31386, 16709, 37412, 679, 68082, 64155, 269, 11012, 458, 401, 24756, 15704, 8443, 8166, 1325, 976, 77, 16709, 70, 16709, 1396, 1248]`
- tokens: `['Go', 'ĠÃ±', 'ok', 'id', 'h', 'akar', 'ru', 'i', 'Ġpriv', 'ado', 'Ġog', 'Ã³b', 'ai', 'Ġma', 'ith', 'i', 'Ã¯', 'rr', 'Ã¯', 'biol', 'able', '.go', 'Ġley', 'Ġs', 'ansion', 'and', 'od', 'amo', 'Ġpenal', 'mente', 'Ġtom', 'ax', 'ian', 'k', 'Ã¯', 'd', 'Ã¯', 'Ġac', 'âĢ¦']`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

**GLM-5.2** — 40 tokens, round-trip ✅
- ids: `[10845, 1683, 109, 562, 307, 71, 585, 1118, 1963, 144464, 7350, 1794, 50078, 7491, 410, 72, 37377, 634, 37377, 8220, 337, 480, 17974, 59994, 274, 10496, 437, 347, 21053, 46046, 12535, 311, 2810, 1103, 74, 37377, 67, 37377, 1613, 1940]`
- tokens: `['Go', 'ĠÃ', '±', 'ok', 'id', 'h', 'ak', 'arr', 'ui', 'Ġprivado', 'Ġog', 'Ã³', 'bai', 'Ġma', 'ith', 'i', 'Ã¯', 'rr', 'Ã¯', 'bi', 'ol', 'able', '.go', 'Ġley', 'Ġs', 'ansion', 'and', 'od', 'amo', 'Ġpenal', 'mente', 'Ġto', 'max', 'ian', 'k', 'Ã¯', 'd', 'Ã¯', 'Ġac', 'âĢ¦']`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

**Kimi K2.6** — 41 tokens, round-trip ✅
- ids: `[14552, 3648, 109, 687, 143741, 732, 3911, 3281, 9317, 5695, 17969, 3752, 77751, 14009, 420, 72, 44187, 1351, 44187, 10938, 360, 586, 38268, 655, 88, 278, 15007, 516, 386, 40869, 90842, 27863, 308, 5354, 72, 1730, 44187, 67, 44187, 1871] ...`
- tokens: `['Go', 'ĠÃ', '±', 'ok', 'idh', 'ak', 'arr', 'ui', 'Ġpriv', 'ado', 'Ġog', 'Ã³', 'bai', 'Ġma', 'ith', 'i', 'Ã¯', 'rr', 'Ã¯', 'bi', 'ol', 'able', '.go', 'Ġle', 'y', 'Ġs', 'ansion', 'and', 'od', 'amo', 'Ġpenal', 'mente', 'Ġto', 'max', 'i', 'ank', 'Ã¯', 'd', 'Ã¯', 'Ġac'] ...`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

**NLLB-200** — 35 tokens, round-trip ❌
- ids: `[1961, 2407, 91, 1734, 3924, 123487, 182560, 411, 248179, 7778, 112, 6725, 15763, 248067, 248654, 181, 1455, 2300, 248075, 562, 20077, 1955, 1037, 190, 129, 977, 2007, 8022, 71471, 1678, 1699, 158526, 248654, 762, 284]`
- tokens: `['▁Go', '▁ñ', 'ok', 'idh', 'akar', 'rui', '▁privado', '▁og', 'ó', 'bai', '▁ma', 'ithi', 'ïr', 'r', 'ï', 'bi', 'ola', 'ble', '.', 'go', '▁ley', '▁san', 'sion', 'and', 'od', 'amo', '▁pen', 'almente', '▁toma', 'xi', 'ank', 'ïd', 'ï', '▁ac', '...']`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

**ByT5 (pure byte-level)** — 109 tokens, round-trip ✅
- ids: `[74, 114, 35, 198, 180, 114, 110, 108, 103, 107, 100, 110, 100, 117, 117, 120, 108, 35, 115, 117, 108, 121, 100, 103, 114, 35, 114, 106, 198, 182, 101, 100, 108, 35, 112, 100, 108, 119, 107, 108] ...`
- tokens: `['G', 'o', ' ', 'Ã', '±', 'o', 'k', 'i', 'd', 'h', 'a', 'k', 'a', 'r', 'r', 'u', 'i', ' ', 'p', 'r', 'i', 'v', 'a', 'd', 'o', ' ', 'o', 'g', 'Ã', '³', 'b', 'a', 'i', ' ', 'm', 'a', 'i', 't', 'h', 'i'] ...`
- decoded: `Go ñokidhakarrui privado ogóbai maithiïrrïbiolable.go ley sansionandodamo penalmente tomaxiankïdï ac…`

---
### tla — Tepehuan, Southwestern

**Source text (first 100 chars):**
> Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…

**Tachiwin (ours)** — 36 tokens, round-trip ✅
- ids: `[14831, 714, 1192, 673, 1211, 697, 3367, 621, 957, 578, 1819, 12603, 1819, 1278, 2308, 58111, 33647, 27253, 1162, 63702, 18894, 61470, 2819, 4924, 6453, 655, 21969, 49475, 6453, 798, 714, 1192, 673, 1211, 47322, 1506]`
- tokens: `['Nach', 'Ġch', 'uâĢĻ', 'Ġi', 'amp', 'ix', 'Ġna', 'ab', 'atĠ', 'Ã±', 'iâĢĻ', 'okĠk', 'iâĢĻ', 'nĠt', 'Ã®', 'ĠtÃ®', 'Ã®t', 'Ã®âĢĻ', 'ĠM', 'iâĢĻp', 'ĠxiĠch', 'uĠjiÃ±', 'ko', 'idh', 'aâĢĻĠn', 'ap', 'ĠbaâĢĻ', 'Ġmachi', 'aâĢĻĠn', 'ach', 'Ġch', 'uâĢĻ', 'Ġi', 'amp', 'Ã®x', 'âĢ¦']`
- decoded: `Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…`

**GPT-2** — 66 tokens, round-trip ✅
- ids: `[45, 620, 442, 84, 447, 247, 1312, 696, 844, 12385, 397, 265, 6184, 109, 72, 447, 247, 482, 47748, 447, 247, 77, 256, 34803, 256, 34803, 34803, 83, 34803, 447, 247, 13756, 447, 247, 79, 2124, 72, 442, 84, 474] ...`
- tokens: `['N', 'ach', 'Ġch', 'u', 'âĢ', 'Ļ', 'Ġi', 'amp', 'ix', 'Ġna', 'ab', 'at', 'ĠÃ', '±', 'i', 'âĢ', 'Ļ', 'ok', 'Ġki', 'âĢ', 'Ļ', 'n', 'Ġt', 'Ã®', 'Ġt', 'Ã®', 'Ã®', 't', 'Ã®', 'âĢ', 'Ļ', 'ĠMi', 'âĢ', 'Ļ', 'p', 'Ġx', 'i', 'Ġch', 'u', 'Ġj'] ...`
- decoded: `Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 48 tokens, round-trip ✅
- ids: `[77019, 96899, 529, 602, 1141, 953, 4415, 370, 266, 1717, 109, 72, 529, 564, 20548, 61131, 259, 25108, 259, 25108, 77422, 25108, 529, 21402, 529, 79, 38690, 96899, 74985, 5771, 74, 590, 4317, 529, 26944, 13081, 529, 8002, 689, 529] ...`
- tokens: `['Nach', ' chu', '’', ' i', 'amp', 'ix', ' na', 'ab', 'at', ' �', '�', 'i', '’', 'ok', ' ki', '’n', ' t', 'î', ' t', 'î', 'ît', 'î', '’', ' Mi', '’', 'p', ' xi', ' chu', ' ji', 'ñ', 'k', 'oid', 'ha', '’', ' nap', ' ba', '’', ' mach', 'ia', '’'] ...`
- decoded: `Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…`

**GPT-4o / GPT-5.x (o200k_base)** — 45 tokens, round-trip ✅
- ids: `[41939, 29148, 438, 575, 1515, 1128, 898, 41831, 47973, 72, 93251, 3314, 14087, 260, 2687, 260, 2687, 33077, 2687, 438, 13236, 438, 79, 26869, 29148, 24235, 1871, 3593, 315, 1716, 438, 12739, 3079, 438, 4056, 535, 438, 5547, 29148, 438] ...`
- tokens: `['Nach', ' chu', '’', ' i', 'amp', 'ix', ' na', 'abat', ' ñ', 'i', '’ok', ' ki', '’n', ' t', 'î', ' t', 'î', 'ît', 'î', '’', ' Mi', '’', 'p', ' xi', ' chu', ' ji', 'ñ', 'ko', 'id', 'ha', '’', ' nap', ' ba', '’', ' mach', 'ia', '’', ' nach', ' chu', '’'] ...`
- decoded: `Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…`

**Gemma 4** — 47 tokens, round-trip ✅
- ids: `[54628, 24822, 236858, 858, 1414, 1205, 1784, 48033, 131079, 236747, 236858, 680, 5579, 236858, 236749, 494, 237411, 494, 237411, 29858, 237411, 236858, 14402, 236858, 236758, 40702, 24822, 21327, 237168, 236767, 1433, 2118, 236858, 13420, 5394, 236858, 3795, 722, 236858, 8519] ...`
- tokens: `['Nach', '▁chu', '’', '▁i', 'amp', 'ix', '▁na', 'abat', '▁ñ', 'i', '’', 'ok', '▁ki', '’', 'n', '▁t', 'î', '▁t', 'î', 'ît', 'î', '’', '▁Mi', '’', 'p', '▁xi', '▁chu', '▁ji', 'ñ', 'k', 'oid', 'ha', '’', '▁nap', '▁ba', '’', '▁mach', 'ia', '’', '▁nach'] ...`
- decoded: `Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…`

**Meta Muse Glimmer** — 46 tokens, round-trip ✅
- ids: `[42792, 16940, 524, 597, 1594, 1057, 1181, 42705, 131440, 85, 524, 599, 7829, 19134, 260, 7032, 260, 7032, 36657, 7032, 524, 12343, 524, 92, 39010, 16940, 24438, 2261, 87, 908, 2200, 524, 11914, 4783, 524, 5265, 501, 524, 5388, 16940] ...`
- tokens: `['Nach', 'Ġchu', 'âĢĻ', 'Ġi', 'amp', 'ix', 'Ġna', 'abat', 'ĠÃ±', 'i', 'âĢĻ', 'ok', 'Ġki', 'âĢĻn', 'Ġt', 'Ã®', 'Ġt', 'Ã®', 'Ã®t', 'Ã®', 'âĢĻ', 'ĠMi', 'âĢĻ', 'p', 'Ġxi', 'Ġchu', 'Ġji', 'Ã±', 'k', 'oid', 'ha', 'âĢĻ', 'Ġnap', 'Ġba', 'âĢĻ', 'Ġmach', 'ia', 'âĢĻ', 'Ġnach', 'Ġchu'] ...`
- decoded: `Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…`

**Mistral Large 3** — 38 tokens, round-trip ❌
- ids: `[23072, 1331, 2386, 2372, 2111, 2302, 50710, 1241, 1655, 13775, 1594, 1238, 1116, 1238, 1238, 1116, 1238, 1077, 1586, 1120, 1521, 1117, 5297, 1241, 3505, 1327, 9545, 1466, 1098, 1325, 1664, 1911, 1664, 1331, 2386, 2372, 1238, 1120]`
- tokens: `['Nach', 'ch', 'ui', 'amp', 'ix', 'na', 'abat', 'ñ', 'io', 'kk', 'int', 'î', 't', 'î', 'î', 't', 'î', 'M', 'ip', 'x', 'ich', 'u', 'ji', 'ñ', 'ko', 'id', 'han', 'ap', 'b', 'am', 'ach', 'ian', 'ach', 'ch', 'ui', 'amp', 'î', 'x']`
- decoded: `NachchuiampixnaabatñiokkintîtîîtîMipxichujiñkoidhanapbamachianachchuiampîx`

**Qwen3.8** — 47 tokens, round-trip ✅
- ids: `[73322, 92486, 515, 585, 1085, 911, 4176, 172089, 1624, 109, 72, 515, 547, 19345, 58005, 259, 23381, 259, 23381, 73711, 23381, 515, 20112, 515, 79, 36346, 92486, 71374, 5476, 74, 573, 4084, 515, 25035, 12422, 515, 7597, 667, 515, 13644] ...`
- tokens: `['Nach', 'Ġchu', 'âĢĻ', 'Ġi', 'amp', 'ix', 'Ġna', 'abat', 'ĠÃ', '±', 'i', 'âĢĻ', 'ok', 'Ġki', 'âĢĻn', 'Ġt', 'Ã®', 'Ġt', 'Ã®', 'Ã®t', 'Ã®', 'âĢĻ', 'ĠMi', 'âĢĻ', 'p', 'Ġxi', 'Ġchu', 'Ġji', 'Ã±', 'k', 'oid', 'ha', 'âĢĻ', 'Ġnap', 'Ġba', 'âĢĻ', 'Ġmach', 'ia', 'âĢĻ', 'Ġnach'] ...`
- decoded: `Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…`

**DeepSeek-V4-Flash** — 47 tokens, round-trip ✅
- ids: `[85850, 85634, 442, 1008, 2030, 1423, 3119, 92946, 110007, 75, 442, 633, 26191, 442, 80, 259, 11462, 259, 11462, 46645, 11462, 442, 21857, 442, 82, 44357, 85634, 33849, 5119, 77, 1797, 4059, 442, 21662, 15489, 442, 5526, 601, 442, 13598] ...`
- tokens: `['Nach', 'Ġchu', 'âĢĻ', 'Ġi', 'amp', 'ix', 'Ġna', 'abat', 'ĠÃ±', 'i', 'âĢĻ', 'ok', 'Ġki', 'âĢĻ', 'n', 'Ġt', 'Ã®', 'Ġt', 'Ã®', 'Ã®t', 'Ã®', 'âĢĻ', 'ĠMi', 'âĢĻ', 'p', 'Ġxi', 'Ġchu', 'Ġji', 'Ã±', 'k', 'oid', 'ha', 'âĢĻ', 'Ġnap', 'Ġba', 'âĢĻ', 'Ġmach', 'ia', 'âĢĻ', 'Ġnach'] ...`
- decoded: `Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…`

**GLM-5.2** — 48 tokens, round-trip ✅
- ids: `[75315, 94994, 527, 600, 1121, 941, 4317, 370, 266, 1683, 109, 72, 527, 562, 19915, 59613, 259, 24069, 259, 24069, 75714, 24069, 527, 20696, 527, 79, 37395, 94994, 73311, 5653, 74, 588, 4223, 527, 25778, 12783, 527, 7845, 685, 527] ...`
- tokens: `['Nach', 'Ġchu', 'âĢĻ', 'Ġi', 'amp', 'ix', 'Ġna', 'ab', 'at', 'ĠÃ', '±', 'i', 'âĢĻ', 'ok', 'Ġki', 'âĢĻn', 'Ġt', 'Ã®', 'Ġt', 'Ã®', 'Ã®t', 'Ã®', 'âĢĻ', 'ĠMi', 'âĢĻ', 'p', 'Ġxi', 'Ġchu', 'Ġji', 'Ã±', 'k', 'oid', 'ha', 'âĢĻ', 'Ġnap', 'Ġba', 'âĢĻ', 'Ġmach', 'ia', 'âĢĻ'] ...`
- decoded: `Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…`

**Kimi K2.6** — 50 tokens, round-trip ✅
- ids: `[154172, 650, 84, 553, 1032, 2139, 1274, 7915, 153453, 3648, 109, 72, 553, 687, 29410, 122589, 258, 18349, 258, 18349, 146004, 18349, 553, 38089, 553, 79, 51021, 650, 84, 61382, 13740, 74, 1012, 4581, 553, 35917, 23163, 553, 12506, 985] ...`
- tokens: `['Nach', 'Ġch', 'u', 'âĢĻ', 'Ġi', 'amp', 'ix', 'Ġna', 'abat', 'ĠÃ', '±', 'i', 'âĢĻ', 'ok', 'Ġki', 'âĢĻn', 'Ġt', 'Ã®', 'Ġt', 'Ã®', 'Ã®t', 'Ã®', 'âĢĻ', 'ĠMi', 'âĢĻ', 'p', 'Ġxi', 'Ġch', 'u', 'Ġji', 'Ã±', 'k', 'oid', 'ha', 'âĢĻ', 'Ġnap', 'Ġba', 'âĢĻ', 'Ġmach', 'ia'] ...`
- decoded: `Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…`

**NLLB-200** — 42 tokens, round-trip ❌
- ids: `[30448, 1514, 3, 30, 66694, 62, 36431, 41700, 3, 91, 337, 3, 248063, 233942, 233942, 26927, 248548, 3, 1583, 3, 248077, 3512, 1514, 850, 248428, 353, 58634, 3, 4209, 161, 3, 11705, 97, 3, 5139, 1514, 3, 30, 897, 248548] ...`
- tokens: `['▁Nach', '▁chu', '<unk>', '▁i', 'ampix', '▁na', 'abat', '▁ñi', '<unk>', 'ok', '▁ki', '<unk>', 'n', '▁tî', '▁tî', 'ît', 'î', '<unk>', '▁Mi', '<unk>', 'p', '▁xi', '▁chu', '▁ji', 'ñ', 'ko', 'idha', '<unk>', '▁nap', '▁ba', '<unk>', '▁mach', 'ia', '<unk>', '▁nach', '▁chu', '<unk>', '▁i', 'amp', 'î'] ...`
- decoded: `Nach chu<unk> iampix naabat ñi<unk>ok ki<unk>n tî tîîtî<unk> Mi<unk>p xi chu jiñkoidha<unk> nap ba<u…`

**ByT5 (pure byte-level)** — 128 tokens, round-trip ✅
- ids: `[81, 100, 102, 107, 35, 102, 107, 120, 229, 131, 156, 35, 108, 100, 112, 115, 108, 123, 35, 113, 100, 100, 101, 100, 119, 35, 198, 180, 108, 229, 131, 156, 114, 110, 35, 110, 108, 229, 131, 156] ...`
- tokens: `['N', 'a', 'c', 'h', ' ', 'c', 'h', 'u', 'â', '\x80', '\x99', ' ', 'i', 'a', 'm', 'p', 'i', 'x', ' ', 'n', 'a', 'a', 'b', 'a', 't', ' ', 'Ã', '±', 'i', 'â', '\x80', '\x99', 'o', 'k', ' ', 'k', 'i', 'â', '\x80', '\x99'] ...`
- decoded: `Nach chu’ iampix naabat ñi’ok ki’n tî tîîtî’ Mi’p xi chu jiñkoidha’ nap ba’ machia’ nach chu’ iampîx…`

---
### stp — Oꞌdam

**Source text (first 100 chars):**
> tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …

**Tachiwin (ours)** — 34 tokens, round-trip ✅
- ids: `[866, 859, 15658, 1437, 2811, 2749, 46418, 1353, 49798, 11600, 20755, 363, 2668, 985, 3572, 971, 320, 775, 7521, 831, 598, 3013, 46693, 31382, 1353, 1265, 10982, 956, 735, 61995, 956, 30309, 15658, 1506]`
- tokens: `['tu', 'iy', 'iĠgoĠ', 'ba', 'ana', 'iĠku', 'aiy', 'iĠg', 'oĠtak', 'ukuĠ', 'Alejand', 'r', 'inaĠ', 'Ch', 'apar', 'roĠ', 'G', 'oĠt', 'aak', 'uk', 'il', 'dh', 'aĠjat', 'adh', 'iĠg', 'oĠj', 'aaĠk', 'Ã¯', 'ik', 'Ã¯x', 'Ã¯', ',Ġdi', 'iĠgoĠ', 'âĢ¦']`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

**GPT-2** — 45 tokens, round-trip ✅
- ids: `[28047, 7745, 72, 467, 26605, 272, 1872, 479, 84, 1872, 48111, 467, 256, 461, 33263, 9300, 73, 392, 22267, 15954, 34852, 1514, 20486, 461, 2724, 688, 3099, 474, 265, 324, 5303, 467, 474, 7252, 479, 26884, 1134, 26884, 87, 26884] ...`
- tokens: `['tu', 'iy', 'i', 'Ġgo', 'Ġba', 'an', 'ai', 'Ġk', 'u', 'ai', 'yi', 'Ġgo', 'Ġt', 'ak', 'uku', 'ĠAle', 'j', 'and', 'rina', 'ĠChap', 'arro', 'ĠGo', 'Ġta', 'ak', 'uk', 'ild', 'ha', 'Ġj', 'at', 'ad', 'hi', 'Ġgo', 'Ġj', 'aa', 'Ġk', 'Ã¯', 'ik', 'Ã¯', 'x', 'Ã¯'] ...`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 43 tokens, round-trip ✅
- ids: `[83, 2005, 39172, 733, 13081, 276, 2192, 37700, 2192, 39172, 733, 18608, 36834, 19623, 73, 438, 41071, 27747, 82301, 6122, 9637, 587, 3178, 699, 4317, 503, 266, 329, 6151, 733, 503, 5418, 597, 38672, 1609, 38672, 87, 38672, 11, 1891] ...`
- tokens: `['t', 'ui', 'yi', ' go', ' ba', 'an', 'ai', ' ku', 'ai', 'yi', ' go', ' tak', 'uku', ' Ale', 'j', 'and', 'rina', ' Chap', 'arro', ' Go', ' ta', 'ak', 'uk', 'ild', 'ha', ' j', 'at', 'ad', 'hi', ' go', ' j', 'aa', ' k', 'ï', 'ik', 'ï', 'x', 'ï', ',', ' di'] ...`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

**GPT-4o / GPT-5.x (o200k_base)** — 39 tokens, round-trip ✅
- ids: `[83, 1866, 10246, 810, 70851, 1361, 2556, 1361, 10246, 810, 2188, 13673, 21076, 73, 104878, 1522, 32734, 69490, 7857, 105634, 1160, 923, 1716, 63340, 88794, 810, 3165, 64, 372, 9954, 507, 9954, 87, 9954, 11, 1320, 72, 810, 3762]`
- tokens: `['t', 'ui', 'yi', ' go', ' baan', 'ai', ' ku', 'ai', 'yi', ' go', ' tak', 'uku', ' Ale', 'j', 'andr', 'ina', ' Chap', 'arro', ' Go', ' taak', 'uk', 'ild', 'ha', ' jat', 'adhi', ' go', ' ja', 'a', ' k', 'ï', 'ik', 'ï', 'x', 'ï', ',', ' di', 'i', ' go', ' …']`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

**Gemma 4** — 39 tokens, round-trip ✅
- ids: `[236745, 2450, 18846, 817, 216999, 1389, 10115, 1389, 18846, 817, 2660, 21860, 64833, 624, 37842, 17628, 68901, 3764, 5787, 628, 1490, 938, 2118, 58033, 97959, 817, 4828, 236746, 620, 238527, 727, 238527, 236781, 238527, 236764, 1001, 236747, 817, 7881]`
- tokens: `['t', 'ui', 'yi', '▁go', '▁baan', 'ai', '▁ku', 'ai', 'yi', '▁go', '▁tak', 'uku', '▁Alej', 'and', 'rina', '▁Chap', 'arro', '▁Go', '▁ta', 'ak', 'uk', 'ild', 'ha', '▁jat', 'adhi', '▁go', '▁ja', 'a', '▁k', 'ï', 'ik', 'ï', 'x', 'ï', ',', '▁di', 'i', '▁go', '▁…']`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[96, 1544, 16541, 1142, 4783, 270, 1128, 9170, 1128, 16541, 1142, 2399, 22392, 68576, 429, 62216, 36434, 57240, 3403, 174355, 1036, 992, 2200, 79205, 331, 5703, 1142, 4088, 77, 383, 14323, 558, 14323, 100, 14323, 24, 814, 85, 1142, 4410]`
- tokens: `['t', 'ui', 'yi', 'Ġgo', 'Ġba', 'an', 'ai', 'Ġku', 'ai', 'yi', 'Ġgo', 'Ġtak', 'uku', 'ĠAlej', 'and', 'rina', 'ĠChap', 'arro', 'ĠGo', 'Ġtaak', 'uk', 'ild', 'ha', 'Ġjat', 'ad', 'hi', 'Ġgo', 'Ġja', 'a', 'Ġk', 'Ã¯', 'ik', 'Ã¯', 'x', 'Ã¯', ',', 'Ġdi', 'i', 'Ġgo', 'ĠâĢ¦']`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

**Mistral Large 3** — 38 tokens, round-trip ❌
- ids: `[1116, 2386, 1121, 1351, 20346, 3088, 15636, 2464, 1121, 1351, 1360, 1489, 28458, 1065, 36811, 1421, 36955, 104061, 35145, 1071, 6178, 1489, 2699, 1999, 1104, 93056, 56881, 7378, 2922, 1489, 1239, 1552, 1239, 1120, 1239, 1044, 7173, 7378]`
- tokens: `['t', 'ui', 'y', 'ig', 'oba', 'ana', 'iku', 'ai', 'y', 'ig', 'ot', 'ak', 'uku', 'A', 'lej', 'and', 'rina', 'Chap', 'arro', 'G', 'ota', 'ak', 'uk', 'ild', 'h', 'ajat', 'adh', 'igo', 'ja', 'ak', 'ï', 'ik', 'ï', 'x', 'ï', ',', 'di', 'igo']`
- decoded: `tuiyigobaanaikuaiyigotakukuAlejandrinaChaparroGotaakukildhajatadhigojaakïikïxï,diigo`

**Qwen3.8** — 39 tokens, round-trip ✅
- ids: `[211645, 36814, 708, 244478, 2075, 35390, 2075, 36814, 708, 17577, 34549, 185223, 429, 38644, 25797, 78402, 5805, 9171, 570, 3001, 676, 4084, 160992, 327, 5834, 708, 492, 5137, 580, 36328, 1524, 36328, 87, 36328, 11, 1789, 72, 708, 4444]`
- tokens: `['tui', 'yi', 'Ġgo', 'Ġbaan', 'ai', 'Ġku', 'ai', 'yi', 'Ġgo', 'Ġtak', 'uku', 'ĠAlej', 'and', 'rina', 'ĠChap', 'arro', 'ĠGo', 'Ġta', 'ak', 'uk', 'ild', 'ha', 'Ġjat', 'ad', 'hi', 'Ġgo', 'Ġj', 'aa', 'Ġk', 'Ã¯', 'ik', 'Ã¯', 'x', 'Ã¯', ',', 'Ġdi', 'i', 'Ġgo', 'ĠâĢ¦']`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

**DeepSeek-V4-Flash** — 41 tokens, round-trip ✅
- ids: `[86, 5016, 35954, 807, 291, 9191, 2238, 25079, 2238, 35954, 807, 10715, 29739, 89492, 458, 39104, 26233, 59361, 3401, 7875, 480, 2104, 975, 4059, 99379, 360, 6366, 807, 597, 7478, 473, 16709, 635, 16709, 90, 16709, 14, 1298, 75, 807] ...`
- tokens: `['t', 'ui', 'yi', 'Ġgo', 'Ġb', 'aan', 'ai', 'Ġku', 'ai', 'yi', 'Ġgo', 'Ġtak', 'uku', 'ĠAlej', 'and', 'rina', 'ĠChap', 'arro', 'ĠGo', 'Ġta', 'ak', 'uk', 'ild', 'ha', 'Ġjat', 'ad', 'hi', 'Ġgo', 'Ġj', 'aa', 'Ġk', 'Ã¯', 'ik', 'Ã¯', 'x', 'Ã¯', ',', 'Ġdi', 'i', 'Ġgo'] ...`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

**GLM-5.2** — 41 tokens, round-trip ✅
- ids: `[83, 1963, 37873, 728, 12783, 276, 2143, 36412, 2143, 37873, 728, 18088, 35555, 150579, 437, 39753, 26563, 80543, 5994, 9446, 585, 3101, 695, 4223, 148559, 329, 6023, 728, 502, 5305, 595, 37377, 1579, 37377, 87, 37377, 11, 1853, 72, 728] ...`
- tokens: `['t', 'ui', 'yi', 'Ġgo', 'Ġba', 'an', 'ai', 'Ġku', 'ai', 'yi', 'Ġgo', 'Ġtak', 'uku', 'ĠAlej', 'and', 'rina', 'ĠChap', 'arro', 'ĠGo', 'Ġta', 'ak', 'uk', 'ild', 'ha', 'Ġjat', 'ad', 'hi', 'Ġgo', 'Ġj', 'aa', 'Ġk', 'Ã¯', 'ik', 'Ã¯', 'x', 'Ã¯', ',', 'Ġdi', 'i', 'Ġgo'] ...`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[83, 3281, 43483, 970, 23163, 279, 3217, 33843, 3217, 43483, 970, 47963, 60620, 32941, 73, 516, 73310, 57587, 163530, 10519, 17653, 732, 4756, 936, 4581, 712, 266, 357, 9663, 970, 712, 7028, 718, 44187, 2046, 44187, 87, 44187, 11, 2694] ...`
- tokens: `['t', 'ui', 'yi', 'Ġgo', 'Ġba', 'an', 'ai', 'Ġku', 'ai', 'yi', 'Ġgo', 'Ġtak', 'uku', 'ĠAle', 'j', 'and', 'rina', 'ĠChap', 'arro', 'ĠGo', 'Ġta', 'ak', 'uk', 'ild', 'ha', 'Ġj', 'at', 'ad', 'hi', 'Ġgo', 'Ġj', 'aa', 'Ġk', 'Ã¯', 'ik', 'Ã¯', 'x', 'Ã¯', ',', 'Ġdi'] ...`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

**NLLB-200** — 36 tokens, round-trip ❌
- ids: `[30984, 486, 405, 161, 44556, 90, 913, 486, 405, 1102, 1101, 4450, 105598, 39777, 10441, 1591, 312, 1961, 133, 65802, 3932, 102, 19583, 68267, 405, 64729, 8, 248654, 66, 248654, 248153, 248654, 248079, 42544, 405, 622]`
- tokens: `['▁tui', 'yi', '▁go', '▁ba', 'anai', '▁ku', 'ai', 'yi', '▁go', '▁tak', 'uku', '▁Ale', 'jand', 'rina', '▁Cha', 'par', 'ro', '▁Go', '▁ta', 'akuk', 'ild', 'ha', '▁jat', 'adhi', '▁go', '▁jaa', '▁k', 'ï', 'ik', 'ï', 'x', 'ï', ',', '▁dii', '▁go', '▁...']`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

**ByT5 (pure byte-level)** — 106 tokens, round-trip ✅
- ids: `[119, 120, 108, 124, 108, 35, 106, 114, 35, 101, 100, 100, 113, 100, 108, 35, 110, 120, 100, 108, 124, 108, 35, 106, 114, 35, 119, 100, 110, 120, 110, 120, 35, 68, 111, 104, 109, 100, 113, 103] ...`
- tokens: `['t', 'u', 'i', 'y', 'i', ' ', 'g', 'o', ' ', 'b', 'a', 'a', 'n', 'a', 'i', ' ', 'k', 'u', 'a', 'i', 'y', 'i', ' ', 'g', 'o', ' ', 't', 'a', 'k', 'u', 'k', 'u', ' ', 'A', 'l', 'e', 'j', 'a', 'n', 'd'] ...`
- decoded: `tuiyi go baanai kuaiyi go takuku Alejandrina Chaparro Go taakukildha jatadhi go jaa kïikïxï, dii go …`

---
### ocu — pjiekak'joo

**Source text (first 100 chars):**
> Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…

**Tachiwin (ours)** — 34 tokens, round-trip ✅
- ids: `[327, 4025, 3964, 596, 685, 2559, 21018, 1867, 834, 4546, 1848, 644, 897, 31727, 1237, 910, 14327, 11986, 805, 21018, 796, 17146, 624, 644, 45690, 3975, 17146, 561, 2843, 623, 1561, 20486, 2332, 1506]`
- tokens: `['N', 'grup', 'oĠw', 'am', 'ul', 'oĠnd', 'utef', 'by', 'Ġnd', 'erech', 'uĠp', 'aĠt', 'up', 'Ã¸nd', 'iĠÃ±', 'eâĢĻ', 'asun', 'tuĠt', 'end', 'utef', 'bi', 'Ã±jÉĩ', 'Ġp', 'aĠt', 'upÃ¸', 'ndi', 'Ã±jÉĩ', 'Ġn', 'forma', 'ci', 'oĠp', 'aĠndy', 'ets', 'âĢ¦']`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…`

**GPT-2** — 54 tokens, round-trip ✅
- ids: `[45, 48929, 7501, 266, 321, 43348, 299, 67, 315, 891, 1525, 299, 67, 567, 46417, 14187, 256, 929, 24172, 358, 72, 6184, 109, 68, 447, 247, 292, 11157, 4327, 315, 891, 8482, 12654, 73, 133, 229, 14187, 256, 929, 24172] ...`
- tokens: `['N', 'gru', 'po', 'Ġw', 'am', 'ulo', 'Ġn', 'd', 'ut', 'ef', 'by', 'Ġn', 'd', 'ere', 'chu', 'Ġpa', 'Ġt', 'up', 'Ã¸', 'nd', 'i', 'ĠÃ', '±', 'e', 'âĢ', 'Ļ', 'as', 'untu', 'Ġtend', 'ut', 'ef', 'bi', 'Ã±', 'j', 'É', 'ĩ', 'Ġpa', 'Ġt', 'up', 'Ã¸'] ...`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 48 tokens, round-trip ✅
- ids: `[45, 73077, 289, 309, 8938, 15953, 332, 830, 1729, 15953, 486, 66852, 7251, 58485, 6282, 303, 72, 1717, 109, 68, 529, 300, 18731, 8541, 332, 830, 8385, 5771, 73, 133, 229, 7251, 58485, 6282, 303, 72, 5771, 73, 133, 229] ...`
- tokens: `['N', 'grupo', ' w', 'am', 'ulo', ' nd', 'ut', 'ef', 'by', ' nd', 'ere', 'chu', ' pa', ' tup', 'ø', 'nd', 'i', ' �', '�', 'e', '’', 'as', 'untu', ' tend', 'ut', 'ef', 'bi', 'ñ', 'j', '�', '�', ' pa', ' tup', 'ø', 'nd', 'i', 'ñ', 'j', '�', '�'] ...`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…`

**GPT-4o / GPT-5.x (o200k_base)** — 42 tokens, round-trip ✅
- ids: `[45, 128321, 88494, 5953, 5914, 339, 1079, 2345, 5914, 512, 34105, 2428, 84170, 925, 74159, 189813, 91987, 20340, 8367, 339, 1079, 6738, 1871, 73, 133, 229, 2428, 84170, 925, 74159, 1871, 73, 133, 229, 297, 700, 21212, 2428, 5914, 88] ...`
- tokens: `['N', 'grupo', ' wam', 'ulo', ' nd', 'ut', 'ef', 'by', ' nd', 'ere', 'chu', ' pa', ' tup', 'ø', 'ndi', ' ñe', '’as', 'untu', ' tend', 'ut', 'ef', 'bi', 'ñ', 'j', '�', '�', ' pa', ' tup', 'ø', 'ndi', 'ñ', 'j', '�', '�', ' n', 'form', 'acio', ' pa', ' nd', 'y'] ...`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…`

**Gemma 4** — 45 tokens, round-trip ✅
- ids: `[236797, 101099, 515, 546, 8222, 19783, 550, 1172, 2003, 19783, 627, 36943, 3306, 131423, 237465, 50194, 131079, 236744, 236858, 527, 23734, 6316, 550, 1172, 5353, 237168, 236804, 439, 373, 3306, 131423, 237465, 50194, 237168, 236804, 439, 373, 538, 845, 20248] ...`
- tokens: `['N', 'grupo', '▁w', 'am', 'ulo', '▁nd', 'ut', 'ef', 'by', '▁nd', 'ere', 'chu', '▁pa', '▁tup', 'ø', 'ndi', '▁ñ', 'e', '’', 'as', 'untu', '▁tend', 'ut', 'ef', 'bi', 'ñ', 'j', '<0xC9>', '<0x87>', '▁pa', '▁tup', 'ø', 'ndi', 'ñ', 'j', '<0xC9>', '<0x87>', '▁n', 'form', 'acio'] ...`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[58, 84885, 306, 316, 6610, 13357, 318, 1392, 2510, 13357, 519, 35515, 3091, 131063, 3853, 134386, 131440, 81, 92379, 19470, 8789, 318, 1392, 7240, 2261, 86, 144, 229, 3091, 131063, 3853, 134386, 2261, 86, 144, 229, 307, 676, 21495, 3091] ...`
- tokens: `['N', 'grupo', 'Ġw', 'am', 'ulo', 'Ġnd', 'ut', 'ef', 'by', 'Ġnd', 'ere', 'chu', 'Ġpa', 'Ġtup', 'Ã¸', 'ndi', 'ĠÃ±', 'e', 'âĢĻas', 'untu', 'Ġtend', 'ut', 'ef', 'bi', 'Ã±', 'j', 'É', 'ĩ', 'Ġpa', 'Ġtup', 'Ã¸', 'ndi', 'Ã±', 'j', 'É', 'ĩ', 'Ġn', 'form', 'acio', 'Ġpa'] ...`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…`

**Mistral Large 3** — 41 tokens, round-trip ❌
- ids: `[1078, 12362, 35338, 1325, 1366, 2234, 1341, 2263, 3326, 1298, 1441, 1331, 1982, 1269, 1982, 1248, 1298, 1105, 1241, 1101, 1288, 3458, 1341, 1474, 1341, 2263, 8283, 1241, 1106, 6118, 1982, 1248, 1298, 1105, 1241, 17186, 1761, 16295, 1484, 19834] ...`
- tokens: `['N', 'gru', 'pow', 'am', 'ul', 'ond', 'ut', 'ef', 'by', 'nd', 'ere', 'ch', 'up', 'at', 'up', 'ø', 'nd', 'i', 'ñ', 'e', 'as', 'unt', 'ut', 'end', 'ut', 'ef', 'bi', 'ñ', 'j', 'pat', 'up', 'ø', 'nd', 'i', 'ñ', 'jn', 'form', 'aci', 'op', 'andy'] ...`
- decoded: `Ngrupowamulondutefbynderechupatupøndiñeasuntutendutefbiñjpatupøndiñjnformaciopandyets`

**Qwen3.8** — 46 tokens, round-trip ✅
- ids: `[45, 69531, 288, 308, 8498, 15124, 330, 797, 1634, 15124, 475, 63536, 6885, 55463, 211171, 72, 1624, 109, 68, 515, 299, 17688, 8117, 330, 797, 7964, 5476, 73, 133, 229, 6885, 55463, 211171, 72, 5476, 73, 133, 229, 307, 610] ...`
- tokens: `['N', 'grupo', 'Ġw', 'am', 'ulo', 'Ġnd', 'ut', 'ef', 'by', 'Ġnd', 'ere', 'chu', 'Ġpa', 'Ġtup', 'Ã¸nd', 'i', 'ĠÃ', '±', 'e', 'âĢĻ', 'as', 'untu', 'Ġtend', 'ut', 'ef', 'bi', 'Ã±', 'j', 'É', 'ĩ', 'Ġpa', 'Ġtup', 'Ã¸nd', 'i', 'Ã±', 'j', 'É', 'ĩ', 'Ġn', 'form'] ...`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…`

**DeepSeek-V4-Flash** — 50 tokens, round-trip ✅
- ids: `[48, 34845, 4269, 281, 356, 14377, 39350, 333, 1238, 2816, 39350, 717, 46310, 2864, 259, 1425, 6308, 289, 75, 110007, 71, 442, 306, 37094, 7184, 333, 1238, 8453, 5119, 76, 136, 232, 2864, 259, 1425, 6308, 289, 75, 5119, 76] ...`
- tokens: `['N', 'gru', 'po', 'Ġw', 'am', 'ulo', 'Ġnd', 'ut', 'ef', 'by', 'Ġnd', 'ere', 'chu', 'Ġpa', 'Ġt', 'up', 'Ã¸', 'nd', 'i', 'ĠÃ±', 'e', 'âĢĻ', 'as', 'untu', 'Ġtend', 'ut', 'ef', 'bi', 'Ã±', 'j', 'É', 'ĩ', 'Ġpa', 'Ġt', 'up', 'Ã¸', 'nd', 'i', 'Ã±', 'j'] ...`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…`

**GLM-5.2** — 46 tokens, round-trip ✅
- ids: `[45, 71426, 289, 309, 8762, 15569, 332, 823, 1694, 15569, 485, 65273, 7106, 56998, 6151, 303, 72, 1683, 109, 68, 527, 300, 18201, 8375, 332, 823, 8220, 5653, 73, 153193, 7106, 56998, 6151, 303, 72, 5653, 73, 153193, 308, 627] ...`
- tokens: `['N', 'grupo', 'Ġw', 'am', 'ulo', 'Ġnd', 'ut', 'ef', 'by', 'Ġnd', 'ere', 'chu', 'Ġpa', 'Ġtup', 'Ã¸', 'nd', 'i', 'ĠÃ', '±', 'e', 'âĢĻ', 'as', 'untu', 'Ġtend', 'ut', 'ef', 'bi', 'Ã±', 'j', 'Éĩ', 'Ġpa', 'Ġtup', 'Ã¸', 'nd', 'i', 'Ã±', 'j', 'Éĩ', 'Ġn', 'form'] ...`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…`

**Kimi K2.6** — 47 tokens, round-trip ✅
- ids: `[45, 1100, 70593, 284, 336, 21535, 19997, 358, 1183, 3117, 19997, 599, 99292, 13484, 103240, 17443, 118422, 3648, 109, 68, 553, 314, 20918, 11720, 358, 1183, 10938, 13740, 73, 133, 229, 13484, 103240, 17443, 118422, 13740, 73, 133, 229, 326] ...`
- tokens: `['N', 'gr', 'upo', 'Ġw', 'am', 'ulo', 'Ġnd', 'ut', 'ef', 'by', 'Ġnd', 'ere', 'chu', 'Ġpa', 'Ġtup', 'Ã¸', 'ndi', 'ĠÃ', '±', 'e', 'âĢĻ', 'as', 'untu', 'Ġtend', 'ut', 'ef', 'bi', 'Ã±', 'j', 'É', 'ĩ', 'Ġpa', 'Ġtup', 'Ã¸', 'ndi', 'Ã±', 'j', 'É', 'ĩ', 'Ġn'] ...`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…`

**NLLB-200** — 41 tokens, round-trip ❌
- ids: `[1784, 13908, 248064, 8420, 1090, 490, 4712, 248090, 2330, 490, 275, 3469, 308, 47939, 28712, 145, 33027, 3, 32, 3908, 14472, 4712, 248090, 181, 248428, 248086, 3, 308, 47939, 28712, 81498, 248086, 3, 5, 3370, 3907, 308, 490, 248078, 1662] ...`
- tokens: `['▁Ng', 'rup', 'o', '▁wam', 'ulo', '▁nd', 'ute', 'f', 'by', '▁nd', 'ere', 'chu', '▁pa', '▁tup', 'øn', 'di', '▁ñe', '<unk>', 'as', 'untu', '▁tend', 'ute', 'f', 'bi', 'ñ', 'j', '<unk>', '▁pa', '▁tup', 'øn', 'diñ', 'j', '<unk>', '▁n', 'forma', 'cio', '▁pa', '▁nd', 'y', 'ets'] ...`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe<unk>asuntu tendutefbiñj<unk> pa tupøndiñj<unk> nformac…`

**ByT5 (pure byte-level)** — 112 tokens, round-trip ✅
- ids: `[81, 106, 117, 120, 115, 114, 35, 122, 100, 112, 120, 111, 114, 35, 113, 103, 120, 119, 104, 105, 101, 124, 35, 113, 103, 104, 117, 104, 102, 107, 120, 35, 115, 100, 35, 119, 120, 115, 198, 187] ...`
- tokens: `['N', 'g', 'r', 'u', 'p', 'o', ' ', 'w', 'a', 'm', 'u', 'l', 'o', ' ', 'n', 'd', 'u', 't', 'e', 'f', 'b', 'y', ' ', 'n', 'd', 'e', 'r', 'e', 'c', 'h', 'u', ' ', 'p', 'a', ' ', 't', 'u', 'p', 'Ã', '¸'] ...`
- decoded: `Ngrupo wamulo ndutefby nderechu pa tupøndi ñe’asuntu tendutefbiñjɇ pa tupøndiñjɇ nformacio pa ndyets…`

---
### tcf — Mè'phàà Mañuwìín

**Source text (first 100 chars):**
> ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…

**Tachiwin (ours)** — 61 tokens, round-trip ✅
- ids: `[11596, 323, 46837, 2680, 409, 522, 502, 783, 409, 522, 51512, 4934, 9112, 4934, 3388, 46837, 51512, 4934, 1018, 409, 522, 327, 409, 512, 3804, 333, 2644, 317, 409, 512, 1243, 1018, 919, 865, 709, 738, 20581, 7735, 352, 3774] ...`
- tokens: `['ÃĮ', 'J', 'ÃįN', 'ĠG', 'Ã', 'Ĵ', 'Ġ', "'Ġ", 'Ã', 'Ĵ', 'ĠTS', 'Ãį', 'TS', 'Ãį', 'DI', 'ÃįN', 'ĠTS', 'Ãį', 'ĠN', 'Ã', 'Ĵ', 'N', 'Ã', 'Ī', 'ĠX', 'T', 'Ãī', 'D', 'Ã', 'Ī', 'ĠI', 'ĠN', 'Ã¨', 'th', 'Ã³nĠ', 'ag', 'Ã²Ã²', ',Ġni', 'g', 'ajn'] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

**GPT-2** — 81 tokens, round-trip ✅
- ids: `[127, 234, 41, 38638, 45, 402, 127, 240, 705, 6184, 240, 26136, 38638, 4694, 38638, 17931, 38638, 45, 26136, 38638, 399, 127, 240, 45, 127, 230, 44235, 38351, 35, 127, 230, 314, 399, 14064, 400, 18840, 556, 127, 110, 127] ...`
- tokens: `['Ã', 'Į', 'J', 'Ãį', 'N', 'ĠG', 'Ã', 'Ĵ', "Ġ'", 'ĠÃ', 'Ĵ', 'ĠTS', 'Ãį', 'TS', 'Ãį', 'DI', 'Ãį', 'N', 'ĠTS', 'Ãį', 'ĠN', 'Ã', 'Ĵ', 'N', 'Ã', 'Ī', 'ĠXT', 'Ãī', 'D', 'Ã', 'Ī', 'ĠI', 'ĠN', 'Ã¨', 'th', 'Ã³n', 'Ġag', 'Ã', '²', 'Ã'] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 72 tokens, round-trip ✅
- ids: `[127, 234, 41, 53320, 45, 480, 127, 240, 364, 1717, 240, 23822, 53320, 10155, 53320, 18091, 53320, 45, 23822, 53320, 452, 127, 240, 45, 127, 230, 62966, 27887, 35, 127, 230, 358, 452, 4558, 339, 3244, 945, 22980, 22980, 11] ...`
- tokens: `['�', '�', 'J', 'Í', 'N', ' G', '�', '�', " '", ' �', '�', ' TS', 'Í', 'TS', 'Í', 'DI', 'Í', 'N', ' TS', 'Í', ' N', '�', '�', 'N', '�', '�', ' XT', 'É', 'D', '�', '�', ' I', ' N', 'è', 'th', 'ón', ' ag', 'ò', 'ò', ','] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

**GPT-4o / GPT-5.x (o200k_base)** — 62 tokens, round-trip ✅
- ids: `[87838, 41, 8463, 45, 499, 90553, 461, 194850, 34856, 8463, 11118, 8463, 20764, 8463, 45, 34856, 8463, 478, 90553, 45, 33302, 109285, 5859, 35, 33302, 357, 478, 957, 404, 5253, 1017, 3088, 3088, 11, 43392, 46091, 1042, 1042, 261, 69628] ...`
- tokens: `['Ì', 'J', 'Í', 'N', ' G', 'Ò', " '", ' Ò', ' TS', 'Í', 'TS', 'Í', 'DI', 'Í', 'N', ' TS', 'Í', ' N', 'Ò', 'N', 'È', ' XT', 'É', 'D', 'È', ' I', ' N', 'è', 'th', 'ón', ' ag', 'ò', 'ò', ',', ' nig', 'ajn', 'ú', 'ú', ' a', "'w"] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

**Gemma 4** — 65 tokens, round-trip ✅
- ids: `[241898, 236863, 194555, 667, 243197, 756, 236743, 243197, 34654, 238999, 5911, 238999, 9982, 194555, 34654, 238999, 646, 243197, 236797, 239344, 94885, 237642, 236796, 239344, 564, 646, 237022, 594, 1284, 967, 237493, 237493, 236764, 37452, 58618, 237066, 237066, 496, 236789, 236765] ...`
- tokens: `['Ì', 'J', 'ÍN', '▁G', 'Ò', "▁'", '▁', 'Ò', '▁TS', 'Í', 'TS', 'Í', 'DI', 'ÍN', '▁TS', 'Í', '▁N', 'Ò', 'N', 'È', '▁XT', 'É', 'D', 'È', '▁I', '▁N', 'è', 'th', 'ón', '▁ag', 'ò', 'ò', ',', '▁nig', 'ajn', 'ú', 'ú', '▁a', "'", 'w'] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

**Meta Muse Glimmer** — 63 tokens, round-trip ✅
- ids: `[87941, 54, 164826, 477, 136666, 481, 556, 240, 31843, 16302, 9488, 16302, 15313, 164826, 31843, 16302, 448, 136666, 58, 45021, 82633, 9054, 48, 45021, 372, 448, 1459, 418, 4786, 1304, 3156, 3156, 24, 72091, 993, 56145, 1270, 262, 19, 99] ...`
- tokens: `['ÃĮ', 'J', 'ÃįN', 'ĠG', 'ÃĴ', "Ġ'", 'ĠÃ', 'Ĵ', 'ĠTS', 'Ãį', 'TS', 'Ãį', 'DI', 'ÃįN', 'ĠTS', 'Ãį', 'ĠN', 'ÃĴ', 'N', 'ÃĪ', 'ĠXT', 'Ãī', 'D', 'ÃĪ', 'ĠI', 'ĠN', 'Ã¨', 'th', 'Ã³n', 'Ġag', 'Ã²', 'Ã²', ',', 'Ġnig', 'aj', 'nÃº', 'Ãº', 'Ġa', "'", 'w'] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

**Mistral Large 3** — 63 tokens, round-trip ❌
- ids: `[1204, 1074, 1205, 16705, 1210, 1039, 1210, 9983, 1205, 9983, 1205, 29951, 1205, 1078, 9983, 1205, 1078, 1210, 1078, 1200, 32225, 1201, 1068, 1200, 3174, 1232, 1411, 1243, 1110, 1393, 1242, 1242, 24996, 1351, 23246, 1250, 1250, 1097, 1039, 1119] ...`
- tokens: `['Ì', 'J', 'Í', 'NG', 'Ò', "'", 'Ò', 'TS', 'Í', 'TS', 'Í', 'DI', 'Í', 'N', 'TS', 'Í', 'N', 'Ò', 'N', 'È', 'XT', 'É', 'D', 'È', 'IN', 'è', 'th', 'ó', 'n', 'ag', 'ò', 'ò', ',n', 'ig', 'ajn', 'ú', 'ú', 'a', "'", 'w'] ...`
- decoded: `ÌJÍNGÒ'ÒTSÍTSÍDIÍNTSÍNÒNÈXTÉDÈINèthónagòò,nigajnúúa'wóòjúbàrígi'dáxòxtoò,nìtíínxuw`

**Qwen3.8** — 64 tokens, round-trip ✅
- ids: `[152116, 41, 207173, 469, 154990, 359, 1624, 240, 22250, 50467, 9657, 50467, 17099, 207173, 22250, 50467, 443, 154990, 45, 168975, 59781, 25933, 35, 168975, 353, 443, 4311, 337, 3064, 904, 21502, 21502, 11, 79914, 1573, 177835, 6445, 264, 6, 86] ...`
- tokens: `['ÃĮ', 'J', 'ÃįN', 'ĠG', 'ÃĴ', "Ġ'", 'ĠÃ', 'Ĵ', 'ĠTS', 'Ãį', 'TS', 'Ãį', 'DI', 'ÃįN', 'ĠTS', 'Ãį', 'ĠN', 'ÃĴ', 'N', 'ÃĪ', 'ĠXT', 'Ãī', 'D', 'ÃĪ', 'ĠI', 'ĠN', 'Ã¨', 'th', 'Ã³n', 'Ġag', 'Ã²', 'Ã²', ',', 'Ġnig', 'aj', 'nÃº', 'Ãº', 'Ġa', "'", 'w'] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

**DeepSeek-V4-Flash** — 69 tokens, round-trip ✅
- ids: `[127850, 44, 34004, 48, 489, 130, 243, 905, 1067, 243, 42301, 34004, 8324, 34004, 19446, 34004, 48, 42301, 34004, 471, 130, 243, 48, 73419, 2137, 54, 16462, 38, 73419, 342, 471, 2666, 463, 2320, 960, 8644, 8644, 14, 58367, 105199] ...`
- tokens: `['ÃĮ', 'J', 'Ãį', 'N', 'ĠG', 'Ã', 'Ĵ', "Ġ'", 'ĠÃ', 'Ĵ', 'ĠTS', 'Ãį', 'TS', 'Ãį', 'DI', 'Ãį', 'N', 'ĠTS', 'Ãį', 'ĠN', 'Ã', 'Ĵ', 'N', 'ÃĪ', 'ĠX', 'T', 'Ãī', 'D', 'ÃĪ', 'ĠI', 'ĠN', 'Ã¨', 'th', 'Ã³n', 'Ġag', 'Ã²', 'Ã²', ',', 'Ġnig', 'ajn'] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

**GLM-5.2** — 70 tokens, round-trip ✅
- ids: `[127, 234, 41, 51877, 45, 479, 127, 240, 364, 1683, 240, 22904, 51877, 9946, 51877, 17600, 51877, 45, 22904, 51877, 451, 127, 240, 45, 138409, 61432, 26703, 35, 138409, 358, 451, 4458, 339, 3165, 933, 22135, 22135, 11, 82086, 1630] ...`
- tokens: `['Ã', 'Į', 'J', 'Ãį', 'N', 'ĠG', 'Ã', 'Ĵ', "Ġ'", 'ĠÃ', 'Ĵ', 'ĠTS', 'Ãį', 'TS', 'Ãį', 'DI', 'Ãį', 'N', 'ĠTS', 'Ãį', 'ĠN', 'Ã', 'Ĵ', 'N', 'ÃĪ', 'ĠXT', 'Ãī', 'D', 'ÃĪ', 'ĠI', 'ĠN', 'Ã¨', 'th', 'Ã³n', 'Ġag', 'Ã²', 'Ã²', ',', 'Ġnig', 'aj'] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

**Kimi K2.6** — 73 tokens, round-trip ✅
- ids: `[127, 234, 41, 123744, 45, 603, 127, 240, 542, 3648, 240, 30665, 123744, 10941, 123744, 19908, 123744, 45, 30665, 123744, 575, 127, 240, 45, 127, 230, 115921, 39983, 35, 127, 230, 374, 575, 7792, 417, 20693, 1446, 19306, 19306, 11] ...`
- tokens: `['Ã', 'Į', 'J', 'Ãį', 'N', 'ĠG', 'Ã', 'Ĵ', "Ġ'", 'ĠÃ', 'Ĵ', 'ĠTS', 'Ãį', 'TS', 'Ãį', 'DI', 'Ãį', 'N', 'ĠTS', 'Ãį', 'ĠN', 'Ã', 'Ĵ', 'N', 'Ã', 'Ī', 'ĠXT', 'Ãī', 'D', 'Ã', 'Ī', 'ĠI', 'ĠN', 'Ã¨', 'th', 'Ã³n', 'Ġag', 'Ã²', 'Ã²', ','] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

**NLLB-200** — 59 tokens, round-trip ❌
- ids: `[13596, 248194, 249957, 248098, 212, 250568, 238, 18702, 75612, 249957, 21795, 249957, 53768, 249957, 248098, 75612, 249957, 84, 250568, 248098, 249990, 1158, 248102, 249117, 248091, 249990, 117, 84, 248256, 419, 611, 455, 248377, 248377, 248079, 117241, 1043, 248255, 248255, 9] ...`
- tokens: `['▁Ì', 'J', 'Í', 'N', '▁G', 'Ò', "▁'", '▁Ò', '▁TS', 'Í', 'TS', 'Í', 'DI', 'Í', 'N', '▁TS', 'Í', '▁N', 'Ò', 'N', 'È', '▁X', 'T', 'É', 'D', 'È', '▁I', '▁N', 'è', 'th', 'ón', '▁ag', 'ò', 'ò', ',', '▁niga', 'jn', 'ú', 'ú', '▁a'] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

**ByT5 (pure byte-level)** — 132 tokens, round-trip ✅
- ids: `[198, 143, 77, 198, 144, 81, 35, 74, 198, 149, 35, 42, 35, 198, 149, 35, 87, 86, 198, 144, 87, 86, 198, 144, 71, 76, 198, 144, 81, 35, 87, 86, 198, 144, 35, 81, 198, 149, 81, 198] ...`
- tokens: `['Ã', '\x8c', 'J', 'Ã', '\x8d', 'N', ' ', 'G', 'Ã', '\x92', ' ', "'", ' ', 'Ã', '\x92', ' ', 'T', 'S', 'Ã', '\x8d', 'T', 'S', 'Ã', '\x8d', 'D', 'I', 'Ã', '\x8d', 'N', ' ', 'T', 'S', 'Ã', '\x8d', ' ', 'N', 'Ã', '\x92', 'N', 'Ã'] ...`
- decoded: `ÌJÍN GÒ ' Ò TSÍTSÍDIÍN TSÍ NÒNÈ XTÉDÈ I Nèthón agòò, nigajnúú a'wóò júbà rí gi'dá xòxtoò, nìtíín xuw…`

---
### tpx — Meꞌpa̱a̱ Wíꞌi̱i̱n

**Source text (first 100 chars):**
> GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…

**Tachiwin (ours)** — 51 tokens, round-trip ✅
- ids: `[320, 1973, 7713, 6743, 6133, 327, 317, 11596, 4696, 1544, 409, 512, 323, 6762, 2680, 1973, 7713, 6743, 8885, 349, 824, 700, 40673, 3418, 760, 820, 7802, 1238, 15864, 760, 829, 2161, 824, 349, 1238, 15864, 760, 787, 824, 33882] ...`
- tokens: `['G', 'RO', 'OM', 'ING', 'ĠÂ¿', 'N', 'D', 'ÃĮ', 'IĠ', 'Ãĳ', 'Ã', 'Ī', 'J', 'UM', 'ĠG', 'RO', 'OM', 'ING', '?ĠN', 'd', 'Ã¬', 'iĠn', 'ÃłnÃ¬', 'Ġmb', 'Ãł', 'aĠx', 'Ãłb', 'Ã²', 'oĠmb', 'Ãł', 'aĠy', 'aĠgu', 'Ã¬', 'd', 'Ã²', 'oĠmb', 'Ãł', 'aĠs', 'Ã¬', 'gÃ¹'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…`

**GPT-2** — 80 tokens, round-trip ✅
- ids: `[10761, 46, 2662, 2751, 1587, 123, 8575, 127, 234, 40, 6184, 239, 127, 230, 41, 5883, 10863, 46, 2662, 2751, 30, 399, 67, 127, 105, 72, 299, 24247, 77, 127, 105, 285, 65, 24247, 64, 2124, 24247, 65, 127, 110] ...`
- tokens: `['GR', 'O', 'OM', 'ING', 'ĠÂ', '¿', 'ND', 'Ã', 'Į', 'I', 'ĠÃ', 'ĳ', 'Ã', 'Ī', 'J', 'UM', 'ĠGR', 'O', 'OM', 'ING', '?', 'ĠN', 'd', 'Ã', '¬', 'i', 'Ġn', 'Ãł', 'n', 'Ã', '¬', 'Ġm', 'b', 'Ãł', 'a', 'Ġx', 'Ãł', 'b', 'Ã', '²'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 63 tokens, round-trip ✅
- ids: `[38, 51770, 1753, 29386, 8225, 127, 234, 40, 1717, 239, 127, 230, 41, 2864, 480, 51770, 1753, 30, 88468, 24439, 72, 308, 89702, 24439, 10221, 6496, 64, 865, 6496, 65, 22980, 78, 10221, 6496, 64, 13835, 1709, 24439, 67, 22980] ...`
- tokens: `['G', 'ROOM', 'ING', ' ¿', 'ND', '�', '�', 'I', ' �', '�', '�', '�', 'J', 'UM', ' G', 'ROOM', 'ING', '?', ' Nd', 'ì', 'i', ' n', 'àn', 'ì', ' mb', 'à', 'a', ' x', 'à', 'b', 'ò', 'o', ' mb', 'à', 'a', ' ya', ' gu', 'ì', 'd', 'ò'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…`

**GPT-4o / GPT-5.x (o200k_base)** — 59 tokens, round-trip ✅
- ids: `[38, 79932, 2694, 12873, 17538, 87838, 40, 96432, 33302, 41, 4540, 499, 79932, 2694, 30, 42648, 3790, 72, 297, 16750, 3790, 9325, 708, 64, 1215, 708, 65, 3088, 78, 9325, 708, 64, 2289, 1704, 3790, 67, 3088, 78, 9325, 708] ...`
- tokens: `['G', 'ROOM', 'ING', ' ¿', 'ND', 'Ì', 'I', ' Ñ', 'È', 'J', 'UM', ' G', 'ROOM', 'ING', '?', ' Nd', 'ì', 'i', ' n', 'àn', 'ì', ' mb', 'à', 'a', ' x', 'à', 'b', 'ò', 'o', ' mb', 'à', 'a', ' ya', ' gu', 'ì', 'd', 'ò', 'o', ' mb', 'à'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…`

**Gemma 4** — 59 tokens, round-trip ✅
- ids: `[25968, 4206, 2850, 7196, 2885, 241898, 236777, 211499, 239344, 236863, 4200, 36354, 4206, 2850, 236881, 17950, 237241, 236747, 538, 10519, 237241, 19661, 236937, 236746, 1123, 236937, 236763, 237493, 236748, 19661, 236937, 236746, 4334, 1533, 237241, 236753, 237493, 236748, 19661, 236937] ...`
- tokens: `['GRO', 'OM', 'ING', '▁¿', 'ND', 'Ì', 'I', '▁Ñ', 'È', 'J', 'UM', '▁GRO', 'OM', 'ING', '?', '▁Nd', 'ì', 'i', '▁n', 'àn', 'ì', '▁mb', 'à', 'a', '▁x', 'à', 'b', 'ò', 'o', '▁mb', 'à', 'a', '▁ya', '▁gu', 'ì', 'd', 'ò', 'o', '▁mb', 'à'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…`

**Meta Muse Glimmer** — 59 tokens, round-trip ✅
- ids: `[51, 155974, 3107, 12078, 4004, 87941, 53, 109721, 45021, 54, 4343, 477, 155974, 3107, 43, 68762, 2077, 85, 307, 5431, 2077, 11157, 696, 77, 831, 696, 78, 3156, 91, 11157, 696, 77, 4851, 2439, 2077, 80, 3156, 91, 11157, 696] ...`
- tokens: `['G', 'ROOM', 'ING', 'ĠÂ¿', 'ND', 'ÃĮ', 'I', 'ĠÃĳ', 'ÃĪ', 'J', 'UM', 'ĠG', 'ROOM', 'ING', '?', 'ĠNd', 'Ã¬', 'i', 'Ġn', 'Ãłn', 'Ã¬', 'Ġmb', 'Ãł', 'a', 'Ġx', 'Ãł', 'b', 'Ã²', 'o', 'Ġmb', 'Ãł', 'a', 'Ġya', 'Ġgu', 'Ã¬', 'd', 'Ã²', 'o', 'Ġmb', 'Ãł'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…`

**Mistral Large 3** — 54 tokens, round-trip ❌
- ids: `[27437, 11135, 9774, 1191, 6999, 1204, 1073, 1209, 1200, 1074, 11458, 27437, 11135, 9774, 1063, 1078, 1100, 1236, 1259, 1224, 1110, 1236, 14192, 1224, 2753, 1224, 1098, 1242, 3025, 1224, 1417, 15939, 1236, 1100, 1242, 3025, 1224, 1288, 1236, 1103] ...`
- tokens: `['GRO', 'OM', 'ING', '¿', 'ND', 'Ì', 'I', 'Ñ', 'È', 'J', 'UM', 'GRO', 'OM', 'ING', '?', 'N', 'd', 'ì', 'in', 'à', 'n', 'ì', 'mb', 'à', 'ax', 'à', 'b', 'ò', 'omb', 'à', 'ay', 'agu', 'ì', 'd', 'ò', 'omb', 'à', 'as', 'ì', 'g'] ...`
- decoded: `GROOMING¿NDÌIÑÈJUMGROOMING?Ndìinànìmbàaxàbòombàayaguìdòombàasìgùu,nàtami´namiejínsíkí`

**Qwen3.8** — 58 tokens, round-trip ✅
- ids: `[38, 48965, 1658, 27368, 7812, 152116, 40, 1624, 239, 168975, 41, 2705, 469, 48965, 1658, 30, 84353, 22796, 72, 245353, 22796, 9720, 6161, 64, 203804, 65, 21502, 78, 9720, 6161, 64, 13135, 1616, 22796, 67, 21502, 78, 9720, 6161, 64] ...`
- tokens: `['G', 'ROOM', 'ING', 'ĠÂ¿', 'ND', 'ÃĮ', 'I', 'ĠÃ', 'ĳ', 'ÃĪ', 'J', 'UM', 'ĠG', 'ROOM', 'ING', '?', 'ĠNd', 'Ã¬', 'i', 'ĠnÃłn', 'Ã¬', 'Ġmb', 'Ãł', 'a', 'ĠxÃł', 'b', 'Ã²', 'o', 'Ġmb', 'Ãł', 'a', 'Ġya', 'Ġgu', 'Ã¬', 'd', 'Ã²', 'o', 'Ġmb', 'Ãł', 'a'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…`

**DeepSeek-V4-Flash** — 61 tokens, round-trip ✅
- ids: `[33922, 7239, 4951, 21075, 4928, 127850, 43, 1067, 242, 73419, 44, 9820, 45248, 7239, 4951, 33, 81299, 10910, 75, 313, 36931, 10910, 37389, 3221, 67, 1527, 3221, 68, 8644, 81, 37389, 3221, 67, 13639, 1899, 10910, 70, 8644, 81, 37389] ...`
- tokens: `['GRO', 'OM', 'ING', 'ĠÂ¿', 'ND', 'ÃĮ', 'I', 'ĠÃ', 'ĳ', 'ÃĪ', 'J', 'UM', 'ĠGRO', 'OM', 'ING', '?', 'ĠNd', 'Ã¬', 'i', 'Ġn', 'Ãłn', 'Ã¬', 'Ġmb', 'Ãł', 'a', 'Ġx', 'Ãł', 'b', 'Ã²', 'o', 'Ġmb', 'Ãł', 'a', 'Ġya', 'Ġgu', 'Ã¬', 'd', 'Ã²', 'o', 'Ġmb'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…`

**GLM-5.2** — 61 tokens, round-trip ✅
- ids: `[38, 50337, 1718, 28189, 8064, 127, 234, 40, 1683, 239, 138409, 41, 2794, 479, 50337, 1718, 30, 86643, 23466, 72, 308, 87870, 23466, 10011, 6362, 64, 856, 6362, 65, 22135, 78, 10011, 6362, 64, 13517, 1675, 23466, 67, 22135, 78] ...`
- tokens: `['G', 'ROOM', 'ING', 'ĠÂ¿', 'ND', 'Ã', 'Į', 'I', 'ĠÃ', 'ĳ', 'ÃĪ', 'J', 'UM', 'ĠG', 'ROOM', 'ING', '?', 'ĠNd', 'Ã¬', 'i', 'Ġn', 'Ãłn', 'Ã¬', 'Ġmb', 'Ãł', 'a', 'Ġx', 'Ãł', 'b', 'Ã²', 'o', 'Ġmb', 'Ãł', 'a', 'Ġya', 'Ġgu', 'Ã¬', 'd', 'Ã²', 'o'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…`

**Kimi K2.6** — 62 tokens, round-trip ✅
- ids: `[38, 100699, 2798, 159006, 8020, 127, 234, 40, 3648, 239, 127, 230, 41, 4206, 603, 100699, 2798, 30, 105170, 25153, 72, 326, 99735, 25153, 26258, 10615, 64, 1288, 10615, 65, 19306, 78, 26258, 10615, 64, 21676, 2607, 25153, 67, 19306] ...`
- tokens: `['G', 'ROOM', 'ING', 'ĠÂ¿', 'ND', 'Ã', 'Į', 'I', 'ĠÃ', 'ĳ', 'Ã', 'Ī', 'J', 'UM', 'ĠG', 'ROOM', 'ING', '?', 'ĠNd', 'Ã¬', 'i', 'Ġn', 'Ãłn', 'Ã¬', 'Ġmb', 'Ãł', 'a', 'Ġx', 'Ãł', 'b', 'Ã²', 'o', 'Ġmb', 'Ãł', 'a', 'Ġya', 'Ġgu', 'Ã¬', 'd', 'Ã²'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…`

**NLLB-200** — 56 tokens, round-trip ❌
- ids: `[212, 21584, 248199, 48, 248222, 2247, 109511, 250282, 248101, 10848, 249990, 248194, 26231, 212, 21584, 248199, 48, 248222, 248130, 3112, 248429, 248062, 192991, 248429, 1473, 248198, 248060, 397, 134674, 248064, 1473, 248198, 248060, 160, 1396, 248429, 50554, 248064, 1473, 248198] ...`
- tokens: `['▁G', 'RO', 'O', 'MIN', 'G', '▁¿', 'ND', 'Ì', 'I', '▁Ñ', 'È', 'J', 'UM', '▁G', 'RO', 'O', 'MIN', 'G', '?', '▁Nd', 'ì', 'i', '▁nàn', 'ì', '▁mb', 'à', 'a', '▁x', 'àbò', 'o', '▁mb', 'à', 'a', '▁ya', '▁gu', 'ì', 'dò', 'o', '▁mb', 'à'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami ́nami ejín sík…`

**ByT5 (pure byte-level)** — 124 tokens, round-trip ✅
- ids: `[74, 85, 82, 82, 80, 76, 81, 74, 35, 197, 194, 81, 71, 198, 143, 76, 35, 198, 148, 198, 139, 77, 88, 80, 35, 74, 85, 82, 82, 80, 76, 81, 74, 66, 35, 81, 103, 198, 175, 108] ...`
- tokens: `['G', 'R', 'O', 'O', 'M', 'I', 'N', 'G', ' ', 'Â', '¿', 'N', 'D', 'Ã', '\x8c', 'I', ' ', 'Ã', '\x91', 'Ã', '\x88', 'J', 'U', 'M', ' ', 'G', 'R', 'O', 'O', 'M', 'I', 'N', 'G', '?', ' ', 'N', 'd', 'Ã', '¬', 'i'] ...`
- decoded: `GROOMING ¿NDÌI ÑÈJUM GROOMING? Ndìi nànì mbàa xàbòo mbàa ya guìdòo mbàa sìgùu, nàtami´nami ejín síkí…`

---
### tpl — Meꞌpa̱a̱ Wíꞌi̱i̱n

**Source text (first 100 chars):**
> xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…

**Tachiwin (ours)** — 49 tokens, round-trip ✅
- ids: `[1987, 7514, 696, 4314, 502, 4096, 32291, 24301, 40084, 40084, 630, 663, 772, 566, 28514, 823, 4314, 983, 346, 594, 13965, 1092, 3282, 594, 18090, 612, 2812, 5023, 1824, 40673, 33882, 597, 760, 556, 23183, 760, 556, 23183, 760, 556] ...`
- tokens: `['xk', 'Ã¡âĢĻ', 'ts', 'aÃł', 'Ġ', 'ÃŃd', 'Ã²Ġn', 'Ãłk', 'Ã¨Ġ', 'Ã¨Ġ', 'as', 'nd', 'oĠn', 'on', 'ajng', 'ng', 'aÃł', 'ĠÃ±', 'a', 'Ãº', 'Ã¹n', ',Ġm', 'ÃŃĠr', 'Ãº', 'âĢĻk', 'hu', 'Ã¨nĠ', 'ph', 'ÃºĠn', 'ÃłnÃ¬', 'gÃ¹', 'Ġj', 'Ãł', 'Ã¡', 'Ã¡nĠj', 'Ãł', 'Ã¡', 'Ã¡nĠj', 'Ãł', 'Ã¡'] ...`
- decoded: `xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…`

**GPT-2** — 81 tokens, round-trip ✅
- ids: `[87, 74, 6557, 447, 247, 912, 64, 24247, 6184, 255, 67, 127, 110, 299, 24247, 74, 14064, 6184, 101, 355, 358, 78, 1729, 1228, 782, 782, 64, 24247, 6184, 109, 64, 21356, 127, 117, 77, 11, 285, 8836, 374, 21356] ...`
- tokens: `['x', 'k', 'Ã¡', 'âĢ', 'Ļ', 'ts', 'a', 'Ãł', 'ĠÃ', 'Ń', 'd', 'Ã', '²', 'Ġn', 'Ãł', 'k', 'Ã¨', 'ĠÃ', '¨', 'Ġas', 'nd', 'o', 'Ġnon', 'aj', 'ng', 'ng', 'a', 'Ãł', 'ĠÃ', '±', 'a', 'Ãº', 'Ã', '¹', 'n', ',', 'Ġm', 'ÃŃ', 'Ġr', 'Ãº'] ...`
- decoded: `xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 66 tokens, round-trip ✅
- ids: `[87, 74, 1995, 1431, 9258, 6496, 41236, 67, 22980, 308, 6496, 74, 4558, 11676, 439, 90314, 2536, 1662, 983, 63630, 6496, 1717, 109, 64, 6792, 15273, 77, 11, 77426, 436, 6792, 529, 74, 17156, 4558, 77, 1343, 6792, 308, 89702] ...`
- tokens: `['x', 'k', 'á', '’t', 'sa', 'à', ' í', 'd', 'ò', ' n', 'à', 'k', 'è', ' è', ' as', 'ndo', ' non', 'aj', 'ng', 'nga', 'à', ' �', '�', 'a', 'ú', 'ù', 'n', ',', ' mí', ' r', 'ú', '’', 'k', 'hu', 'è', 'n', ' ph', 'ú', ' n', 'àn'] ...`
- decoded: `xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…`

**GPT-4o / GPT-5.x (o200k_base)** — 61 tokens, round-trip ✅
- ids: `[87, 77406, 438, 159417, 708, 5471, 67, 3088, 297, 708, 74, 957, 6272, 472, 168392, 2893, 1255, 892, 27843, 708, 47973, 64, 1042, 123074, 11, 30310, 131252, 438, 74, 6916, 18534, 1391, 1042, 297, 16750, 3790, 70, 3702, 441, 708] ...`
- tokens: `['x', 'ká', '’', 'tsa', 'à', ' í', 'd', 'ò', ' n', 'à', 'k', 'è', ' è', ' as', 'ndo', ' non', 'aj', 'ng', 'nga', 'à', ' ñ', 'a', 'ú', 'ùn', ',', ' mí', ' rú', '’', 'k', 'hu', 'èn', ' ph', 'ú', ' n', 'àn', 'ì', 'g', 'ù', ' j', 'à'] ...`
- decoded: `xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…`

**Gemma 4** — 62 tokens, round-trip ✅
- ids: `[236781, 65154, 236858, 1412, 236746, 236937, 20363, 236753, 237493, 538, 236937, 236767, 237022, 4478, 618, 116275, 1908, 1196, 829, 55542, 236937, 236743, 10560, 237066, 237414, 236749, 236764, 35748, 154702, 236858, 7096, 236756, 37457, 208754, 538, 10519, 237241, 236759, 237414, 673] ...`
- tokens: `['x', 'ká', '’', 'ts', 'a', 'à', '▁í', 'd', 'ò', '▁n', 'à', 'k', 'è', '▁è', '▁as', 'ndo', '▁non', 'aj', 'ng', 'nga', 'à', '▁', 'ña', 'ú', 'ù', 'n', ',', '▁mí', '▁rú', '’', 'kh', 'u', 'èn', '▁phú', '▁n', 'àn', 'ì', 'g', 'ù', '▁j'] ...`
- decoded: `xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…`

**Meta Muse Glimmer** — 60 tokens, round-trip ✅
- ids: `[100, 37590, 524, 1420, 77, 696, 9672, 80, 3156, 307, 696, 87, 1459, 3730, 486, 185749, 1996, 993, 525, 46671, 696, 131440, 77, 1270, 187128, 24, 42926, 174136, 524, 87, 9433, 29909, 102926, 307, 5431, 2077, 83, 2908, 493, 696] ...`
- tokens: `['x', 'kÃ¡', 'âĢĻ', 'ts', 'a', 'Ãł', 'ĠÃŃ', 'd', 'Ã²', 'Ġn', 'Ãł', 'k', 'Ã¨', 'ĠÃ¨', 'Ġas', 'ndo', 'Ġnon', 'aj', 'ng', 'nga', 'Ãł', 'ĠÃ±', 'a', 'Ãº', 'Ã¹n', ',', 'ĠmÃŃ', 'ĠrÃº', 'âĢĻ', 'k', 'hu', 'Ã¨n', 'ĠphÃº', 'Ġn', 'Ãłn', 'Ã¬', 'g', 'Ã¹', 'Ġj', 'Ãł'] ...`
- decoded: `xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…`

**Mistral Large 3** — 64 tokens, round-trip ❌
- ids: `[1120, 1107, 1225, 2392, 1097, 1224, 1237, 1100, 1242, 1110, 1224, 1107, 1232, 1232, 1288, 111419, 1263, 2146, 1716, 70099, 1224, 1241, 1097, 1250, 1249, 1110, 38666, 1237, 1114, 1250, 1107, 17279, 1232, 1110, 1723, 1250, 1110, 1224, 1110, 1236] ...`
- tokens: `['x', 'k', 'á', 'ts', 'a', 'à', 'í', 'd', 'ò', 'n', 'à', 'k', 'è', 'è', 'as', 'ndon', 'on', 'aj', 'ng', 'nga', 'à', 'ñ', 'a', 'ú', 'ù', 'n', ',m', 'í', 'r', 'ú', 'k', 'hu', 'è', 'n', 'ph', 'ú', 'n', 'à', 'n', 'ì'] ...`
- decoded: `xkátsaàídònàkèèasndononajngngaàñaúùn,mírúkhuènphúnànìgùjàáánjàáánjàáánjàáán.Ikhúún`

**Qwen3.8** — 61 tokens, round-trip ✅
- ids: `[87, 161595, 1357, 8808, 6161, 38804, 67, 21502, 307, 6161, 74, 4311, 11094, 430, 86144, 2397, 1573, 938, 60424, 6161, 1624, 109, 64, 6445, 201103, 11, 73715, 427, 6445, 515, 74, 16248, 153250, 177117, 245353, 22796, 70, 14495, 492, 6161] ...`
- tokens: `['x', 'kÃ¡', 'âĢĻt', 'sa', 'Ãł', 'ĠÃŃ', 'd', 'Ã²', 'Ġn', 'Ãł', 'k', 'Ã¨', 'ĠÃ¨', 'Ġas', 'ndo', 'Ġnon', 'aj', 'ng', 'nga', 'Ãł', 'ĠÃ', '±', 'a', 'Ãº', 'Ã¹n', ',', 'ĠmÃŃ', 'Ġr', 'Ãº', 'âĢĻ', 'k', 'hu', 'Ã¨n', 'ĠphÃº', 'ĠnÃłn', 'Ã¬', 'g', 'Ã¹', 'Ġj', 'Ãł'] ...`
- decoded: `xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…`

**DeepSeek-V4-Flash** — 66 tokens, round-trip ✅
- ids: `[90, 56998, 442, 1648, 67, 3221, 223, 28742, 8644, 313, 3221, 77, 2666, 7269, 412, 289, 81, 2408, 1587, 992, 992, 67, 3221, 110007, 67, 4180, 8841, 80, 14, 65832, 494, 4180, 442, 77, 13524, 30281, 1319, 4180, 313, 36931] ...`
- tokens: `['x', 'kÃ¡', 'âĢĻ', 'ts', 'a', 'Ãł', 'Ġ', 'ÃŃd', 'Ã²', 'Ġn', 'Ãł', 'k', 'Ã¨', 'ĠÃ¨', 'Ġas', 'nd', 'o', 'Ġnon', 'aj', 'ng', 'ng', 'a', 'Ãł', 'ĠÃ±', 'a', 'Ãº', 'Ã¹', 'n', ',', 'ĠmÃŃ', 'Ġr', 'Ãº', 'âĢĻ', 'k', 'hu', 'Ã¨n', 'Ġph', 'Ãº', 'Ġn', 'Ãłn'] ...`
- decoded: `xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…`

**GLM-5.2** — 64 tokens, round-trip ✅
- ids: `[87, 134377, 1405, 9078, 6362, 39915, 67, 22135, 308, 6362, 74, 4458, 11417, 438, 88474, 2477, 1630, 968, 62090, 6362, 1683, 109, 64, 6654, 14914, 77, 11, 75718, 435, 6654, 527, 74, 16722, 135820, 1319, 6654, 308, 87870, 23466, 70] ...`
- tokens: `['x', 'kÃ¡', 'âĢĻt', 'sa', 'Ãł', 'ĠÃŃ', 'd', 'Ã²', 'Ġn', 'Ãł', 'k', 'Ã¨', 'ĠÃ¨', 'Ġas', 'ndo', 'Ġnon', 'aj', 'ng', 'nga', 'Ãł', 'ĠÃ', '±', 'a', 'Ãº', 'Ã¹', 'n', ',', 'ĠmÃŃ', 'Ġr', 'Ãº', 'âĢĻ', 'k', 'hu', 'Ã¨n', 'Ġph', 'Ãº', 'Ġn', 'Ãłn', 'Ã¬', 'g'] ...`
- decoded: `xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…`

**Kimi K2.6** — 65 tokens, round-trip ✅
- ids: `[140914, 3187, 1639, 12140, 10615, 51693, 67, 19306, 326, 10615, 74, 7792, 27002, 559, 126243, 3669, 2835, 1487, 95407, 10615, 3648, 109, 64, 9654, 27055, 77, 11, 300, 3831, 521, 9654, 553, 74, 22807, 139329, 1858, 9654, 326, 99735, 25153] ...`
- tokens: `['xk', 'Ã¡', 'âĢĻt', 'sa', 'Ãł', 'ĠÃŃ', 'd', 'Ã²', 'Ġn', 'Ãł', 'k', 'Ã¨', 'ĠÃ¨', 'Ġas', 'ndo', 'Ġnon', 'aj', 'ng', 'nga', 'Ãł', 'ĠÃ', '±', 'a', 'Ãº', 'Ã¹', 'n', ',', 'Ġm', 'ÃŃ', 'Ġr', 'Ãº', 'âĢĻ', 'k', 'hu', 'Ã¨n', 'Ġph', 'Ãº', 'Ġn', 'Ãłn', 'Ã¬'] ...`
- decoded: `xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…`

**NLLB-200** — 50 tokens, round-trip ❌
- ids: `[397, 20818, 3, 56706, 248198, 1287, 50554, 2740, 34716, 1390, 388, 46226, 10859, 248086, 163, 6299, 248198, 18195, 248255, 6519, 248079, 3939, 48245, 3, 248071, 300, 4051, 223139, 192991, 248429, 248073, 248742, 49810, 248140, 856, 49810, 248140, 856, 49810, 248140] ...`
- tokens: `['▁x', 'ká', '<unk>', 'tsa', 'à', '▁í', 'dò', '▁nà', 'kè', '▁è', '▁as', 'ndo', '▁nona', 'j', 'ng', 'nga', 'à', '▁ña', 'ú', 'ùn', ',', '▁mí', '▁rú', '<unk>', 'k', 'hu', 'èn', '▁phú', '▁nàn', 'ì', 'g', 'ù', '▁jà', 'á', 'án', '▁jà', 'á', 'án', '▁jà', 'á'] ...`
- decoded: `xká<unk>tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú<unk>khuèn phú nànìgù jàáán jàáán jàáán jàáán.…`

**ByT5 (pure byte-level)** — 141 tokens, round-trip ✅
- ids: `[123, 110, 198, 164, 229, 131, 156, 119, 118, 100, 198, 163, 35, 198, 176, 103, 198, 181, 35, 113, 198, 163, 110, 198, 171, 35, 198, 171, 35, 100, 118, 113, 103, 114, 35, 113, 114, 113, 100, 109] ...`
- tokens: `['x', 'k', 'Ã', '¡', 'â', '\x80', '\x99', 't', 's', 'a', 'Ã', '\xa0', ' ', 'Ã', '\xad', 'd', 'Ã', '²', ' ', 'n', 'Ã', '\xa0', 'k', 'Ã', '¨', ' ', 'Ã', '¨', ' ', 'a', 's', 'n', 'd', 'o', ' ', 'n', 'o', 'n', 'a', 'j'] ...`
- decoded: `xká’tsaà ídò nàkè è asndo nonajngngaà ñaúùn, mí rú’khuèn phú nànìgù jàáán jàáán jàáán jàáán. Ikhúún’…`

---
### toj — Tojol-ab'al

**Source text (first 100 chars):**
> VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…

**Tachiwin (ours)** — 33 tokens, round-trip ✅
- ids: `[35522, 2899, 355, 2557, 16367, 6223, 1053, 555, 3587, 787, 4270, 354, 598, 3240, 9195, 583, 7287, 43228, 3512, 622, 1441, 553, 48705, 6309, 1274, 587, 2036, 2796, 56602, 2470, 662, 7161, 1506]`
- tokens: `['VIII', '.ĠO', 'j', 'ĠkâĢĻ', 'anx', 'ukĠj', 'aĠg', 'er', 'aĠbâĢĻ', 'aĠs', 'bâĢĻ', 'i', 'il', 'ĠjaĠ', 'EstadosĠ', 'un', 'idosĠ', 'Mejik', 'ano', 'si', ',Ġy', 'al', 'unej', 'ĠbâĢĻ', 'ajt', 'anĠ', 'jaĠ', 'leyĠ', 'bâĢĻaĠ', 'Ts', 'om', 'ane', 'âĢ¦']`
- decoded: `VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…`

**GPT-2** — 55 tokens, round-trip ✅
- ids: `[53, 10855, 13, 440, 73, 479, 447, 247, 272, 87, 2724, 45091, 308, 8607, 275, 447, 247, 64, 264, 65, 447, 247, 72, 346, 45091, 10062, 22484, 555, 312, 418, 2185, 73, 49894, 21707, 11, 331, 282, 1726, 73, 275] ...`
- tokens: `['V', 'III', '.', 'ĠO', 'j', 'Ġk', 'âĢ', 'Ļ', 'an', 'x', 'uk', 'Ġja', 'Ġg', 'era', 'Ġb', 'âĢ', 'Ļ', 'a', 'Ġs', 'b', 'âĢ', 'Ļ', 'i', 'il', 'Ġja', 'ĠEst', 'ados', 'Ġun', 'id', 'os', 'ĠMe', 'j', 'ikan', 'osi', ',', 'Ġy', 'al', 'une', 'j', 'Ġb'] ...`
- decoded: `VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 42 tokens, round-trip ✅
- ids: `[53, 23440, 13, 507, 73, 597, 88161, 87, 3178, 12203, 342, 2473, 293, 40753, 8057, 529, 72, 321, 12203, 64993, 653, 13652, 87245, 23014, 31824, 11, 379, 278, 2957, 73, 293, 529, 1662, 53691, 12203, 61515, 293, 40753, 26132, 316] ...`
- tokens: `['V', 'III', '.', ' O', 'j', ' k', '’an', 'x', 'uk', ' ja', ' g', 'era', ' b', '’a', ' sb', '’', 'i', 'il', ' ja', ' Estados', ' un', 'idos', ' Mej', 'ikan', 'osi', ',', ' y', 'al', 'une', 'j', ' b', '’', 'aj', 'tan', ' ja', ' ley', ' b', '’a', ' Ts', 'om'] ...`
- decoded: `VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…`

**GPT-4o / GPT-5.x (o200k_base)** — 35 tokens, round-trip ✅
- ids: `[175042, 13, 174009, 372, 33653, 87, 1160, 3165, 41161, 287, 11401, 12170, 29942, 311, 3165, 26636, 159289, 119679, 9625, 12409, 11, 60351, 2561, 73, 287, 108081, 47318, 3165, 27348, 287, 11401, 27096, 310, 1986, 1131]`
- tokens: `['VIII', '.', ' Oj', ' k', '’an', 'x', 'uk', ' ja', ' gera', ' b', '’a', ' sb', '’i', 'il', ' ja', ' Estados', ' unidos', ' Mej', 'ikan', 'osi', ',', ' yal', 'une', 'j', ' b', '’aj', 'tan', ' ja', ' ley', ' b', '’a', ' Ts', 'om', 'ane', '…']`
- decoded: `VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[55257, 236761, 113844, 620, 236858, 508, 236781, 1490, 4828, 113176, 518, 236858, 236746, 29165, 236858, 236747, 543, 4828, 30470, 137776, 136718, 7110, 16324, 236764, 210600, 2253, 236804, 518, 236858, 1196, 13257, 4828, 34307, 518, 236858, 236746, 558, 22707, 1629, 237064]`
- tokens: `['VIII', '.', '▁Oj', '▁k', '’', 'an', 'x', 'uk', '▁ja', '▁gera', '▁b', '’', 'a', '▁sb', '’', 'i', 'il', '▁ja', '▁Estados', '▁unidos', '▁Mej', 'ikan', 'osi', ',', '▁yal', 'une', 'j', '▁b', '’', 'aj', 'tan', '▁ja', '▁ley', '▁b', '’', 'a', '▁T', 'som', 'ane', '…']`
- decoded: `VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…`

**Meta Muse Glimmer** — 36 tokens, round-trip ✅
- ids: `[93550, 26, 129229, 383, 49580, 100, 1036, 4088, 71833, 297, 14258, 15977, 70687, 320, 4088, 20417, 445, 5131, 134448, 5345, 13161, 24, 199264, 2661, 86, 297, 133191, 19587, 4088, 27162, 297, 14258, 25466, 317, 1820, 1456]`
- tokens: `['VIII', '.', 'ĠOj', 'Ġk', 'âĢĻan', 'x', 'uk', 'Ġja', 'Ġgera', 'Ġb', 'âĢĻa', 'Ġsb', 'âĢĻi', 'il', 'Ġja', 'ĠEstados', 'Ġun', 'idos', 'ĠMej', 'ikan', 'osi', ',', 'Ġyal', 'une', 'j', 'Ġb', 'âĢĻaj', 'tan', 'Ġja', 'Ġley', 'Ġb', 'âĢĻa', 'ĠTs', 'om', 'ane', 'âĢ¦']`
- decoded: `VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…`

**Mistral Large 3** — 33 tokens, round-trip ❌
- ids: `[36782, 20740, 1106, 4537, 1120, 2699, 1106, 3658, 77239, 8283, 1318, 2922, 14572, 3139, 1384, 5358, 9180, 1106, 7842, 13263, 1044, 12495, 2471, 1106, 1098, 2146, 22604, 1106, 102166, 4402, 1084, 43591, 2868]`
- tokens: `['VIII', '.O', 'j', 'kan', 'x', 'uk', 'j', 'ager', 'abas', 'bi', 'il', 'ja', 'Est', 'ados', 'un', 'idos', 'Me', 'j', 'ikan', 'osi', ',', 'yal', 'une', 'j', 'b', 'aj', 'tan', 'j', 'aley', 'ba', 'T', 'som', 'ane']`
- decoded: `VIII.OjkanxukjagerabasbiiljaEstadosunidosMejikanosi,yalunejbajtanjaleybaTsomane`

**Qwen3.8** — 40 tokens, round-trip ✅
- ids: `[239890, 13, 496, 73, 580, 84057, 87, 3001, 11598, 189131, 292, 38341, 7649, 515, 72, 319, 11598, 61736, 632, 12962, 83171, 21534, 29721, 11, 374, 278, 2792, 73, 292, 515, 1573, 50820, 11598, 58378, 292, 38341, 24281, 315, 2077, 1873]`
- tokens: `['VIII', '.', 'ĠO', 'j', 'Ġk', 'âĢĻan', 'x', 'uk', 'Ġja', 'Ġgera', 'Ġb', 'âĢĻa', 'Ġsb', 'âĢĻ', 'i', 'il', 'Ġja', 'ĠEstados', 'Ġun', 'idos', 'ĠMej', 'ikan', 'osi', ',', 'Ġy', 'al', 'une', 'j', 'Ġb', 'âĢĻ', 'aj', 'tan', 'Ġja', 'Ġley', 'Ġb', 'âĢĻa', 'ĠTs', 'om', 'ane', 'âĢ¦']`
- decoded: `VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[76919, 16, 96889, 473, 442, 276, 90, 2104, 9739, 336, 4150, 291, 442, 67, 32664, 442, 75, 321, 9739, 48466, 612, 13630, 3428, 76, 8437, 21339, 14, 383, 282, 2735, 76, 291, 442, 1587, 14634, 9739, 64155, 291, 442, 67] ...`
- tokens: `['VIII', '.', 'ĠOj', 'Ġk', 'âĢĻ', 'an', 'x', 'uk', 'Ġja', 'Ġg', 'era', 'Ġb', 'âĢĻ', 'a', 'Ġsb', 'âĢĻ', 'i', 'il', 'Ġja', 'ĠEstados', 'Ġun', 'idos', 'ĠMe', 'j', 'ikan', 'osi', ',', 'Ġy', 'al', 'une', 'j', 'Ġb', 'âĢĻ', 'aj', 'tan', 'Ġja', 'Ġley', 'Ġb', 'âĢĻ', 'a'] ...`
- decoded: `VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…`

**GLM-5.2** — 42 tokens, round-trip ✅
- ids: `[53, 22556, 13, 506, 73, 595, 86340, 87, 3101, 11931, 342, 2416, 293, 39438, 7898, 527, 72, 321, 11931, 63436, 650, 13340, 85433, 22167, 30603, 11, 379, 278, 2886, 73, 293, 527, 1630, 52245, 11931, 59994, 293, 39438, 24999, 316] ...`
- tokens: `['V', 'III', '.', 'ĠO', 'j', 'Ġk', 'âĢĻan', 'x', 'uk', 'Ġja', 'Ġg', 'era', 'Ġb', 'âĢĻa', 'Ġsb', 'âĢĻ', 'i', 'il', 'Ġja', 'ĠEstados', 'Ġun', 'idos', 'ĠMej', 'ikan', 'osi', ',', 'Ġy', 'al', 'une', 'j', 'Ġb', 'âĢĻ', 'aj', 'tan', 'Ġja', 'Ġley', 'Ġb', 'âĢĻa', 'ĠTs', 'om'] ...`
- decoded: `VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…`

**Kimi K2.6** — 44 tokens, round-trip ✅
- ids: `[53, 30805, 13, 642, 73, 718, 160486, 87, 4756, 17001, 365, 4411, 291, 161537, 15905, 553, 72, 334, 17001, 86181, 1020, 34856, 6318, 73, 26056, 44966, 11, 364, 283, 4843, 73, 291, 553, 2835, 41696, 17001, 655, 88, 291, 161537] ...`
- tokens: `['V', 'III', '.', 'ĠO', 'j', 'Ġk', 'âĢĻan', 'x', 'uk', 'Ġja', 'Ġg', 'era', 'Ġb', 'âĢĻa', 'Ġsb', 'âĢĻ', 'i', 'il', 'Ġja', 'ĠEstados', 'Ġun', 'idos', 'ĠMe', 'j', 'ikan', 'osi', ',', 'Ġy', 'al', 'une', 'j', 'Ġb', 'âĢĻ', 'aj', 'tan', 'Ġja', 'Ġle', 'y', 'Ġb', 'âĢĻa'] ...`
- decoded: `VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…`

**NLLB-200** — 40 tokens, round-trip ❌
- ids: `[66652, 248075, 140851, 8, 3, 4, 248153, 101, 423, 11817, 16, 3, 248060, 118604, 3, 77155, 423, 15261, 159, 8897, 1680, 74912, 1003, 248079, 9258, 2940, 248086, 16, 3, 3038, 3207, 423, 20077, 16, 3, 248060, 9754, 58, 370, 284]`
- tokens: `['▁VIII', '.', '▁Oj', '▁k', '<unk>', 'an', 'x', 'uk', '▁ja', '▁gera', '▁b', '<unk>', 'a', '▁sb', '<unk>', 'iil', '▁ja', '▁Estados', '▁un', 'idos', '▁Me', 'jikan', 'osi', ',', '▁yal', 'une', 'j', '▁b', '<unk>', 'aj', 'tan', '▁ja', '▁ley', '▁b', '<unk>', 'a', '▁Ts', 'om', 'ane', '...']`
- decoded: `VIII. Oj k<unk>anxuk ja gera b<unk>a sb<unk>iil ja Estados unidos Mejikanosi, yalunej b<unk>ajtan ja…`

**ByT5 (pure byte-level)** — 113 tokens, round-trip ✅
- ids: `[89, 76, 76, 76, 49, 35, 82, 109, 35, 110, 229, 131, 156, 100, 113, 123, 120, 110, 35, 109, 100, 35, 106, 104, 117, 100, 35, 101, 229, 131, 156, 100, 35, 118, 101, 229, 131, 156, 108, 108] ...`
- tokens: `['V', 'I', 'I', 'I', '.', ' ', 'O', 'j', ' ', 'k', 'â', '\x80', '\x99', 'a', 'n', 'x', 'u', 'k', ' ', 'j', 'a', ' ', 'g', 'e', 'r', 'a', ' ', 'b', 'â', '\x80', '\x99', 'a', ' ', 's', 'b', 'â', '\x80', '\x99', 'i', 'i'] ...`
- decoded: `VIII. Oj k’anxuk ja gera b’a sb’iil ja Estados unidos Mejikanosi, yalunej b’ajtan ja ley b’a Tsomane…`

---
### toc — Tutunakú

**Source text (first 100 chars):**
> TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…

**Tachiwin (ours)** — 52 tokens, round-trip ✅
- ids: `[333, 334, 1162, 4825, 17859, 35485, 34428, 1554, 4187, 24596, 4187, 24596, 333, 13104, 1022, 2916, 2598, 322, 1243, 337, 327, 2433, 11159, 4932, 2707, 7519, 42510, 3241, 329, 3955, 1022, 29079, 4167, 337, 1022, 4016, 3241, 3955, 2598, 13104] ...`
- tokens: `['T', 'U', 'ĠM', 'EX', 'KU', 'ĠMO', 'ĠKU', 'AL', 'CH', 'IJ', 'CH', 'IJ', 'T', 'UK', 'ĠT', 'LE', 'ĠK', 'I', 'ĠI', 'X', 'N', 'AM', 'IK', 'IS', 'ĠY', 'AK', 'ATS', 'UN', 'P', 'IL', 'ĠT', 'LAT', 'LA', 'X', 'ĠT', 'UT', 'UN', 'IL', 'ĠK', 'UK'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

**GPT-2** — 51 tokens, round-trip ✅
- ids: `[51, 52, 337, 6369, 42, 52, 13070, 509, 25620, 3398, 23852, 3398, 23852, 51, 15039, 309, 2538, 509, 40, 22631, 45, 2390, 18694, 1797, 575, 10206, 33586, 4944, 47, 4146, 24811, 1404, 13534, 55, 309, 3843, 4944, 4146, 509, 15039] ...`
- tokens: `['T', 'U', 'ĠM', 'EX', 'K', 'U', 'ĠMO', 'ĠK', 'UAL', 'CH', 'IJ', 'CH', 'IJ', 'T', 'UK', 'ĠT', 'LE', 'ĠK', 'I', 'ĠIX', 'N', 'AM', 'IK', 'IS', 'ĠY', 'AK', 'ATS', 'UN', 'P', 'IL', 'ĠTL', 'AT', 'LA', 'X', 'ĠT', 'UT', 'UN', 'IL', 'ĠK', 'UK'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 50 tokens, round-trip ✅
- ids: `[99682, 386, 3337, 42, 52, 11672, 735, 16788, 2198, 77786, 2198, 77786, 51, 25554, 350, 877, 735, 40, 40812, 45, 1428, 29661, 1669, 816, 12173, 50207, 1899, 47, 1750, 30715, 835, 43, 3027, 350, 1406, 1899, 1750, 735, 25554, 1112] ...`
- tokens: `['TU', ' M', 'EX', 'K', 'U', ' MO', ' K', 'UAL', 'CH', 'IJ', 'CH', 'IJ', 'T', 'UK', ' T', 'LE', ' K', 'I', ' IX', 'N', 'AM', 'IK', 'IS', ' Y', 'AK', 'ATS', 'UN', 'P', 'IL', ' TL', 'AT', 'L', 'AX', ' T', 'UT', 'UN', 'IL', ' K', 'UK', 'UL'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

**GPT-4o / GPT-5.x (o200k_base)** — 47 tokens, round-trip ✅
- ids: `[94482, 391, 3922, 109131, 25141, 658, 24823, 3583, 86854, 3583, 86854, 51, 25071, 353, 1400, 110949, 63112, 174660, 22091, 2291, 865, 14587, 42222, 2926, 47, 2654, 44846, 170163, 5202, 353, 2260, 2926, 2654, 658, 25071, 1949, 6258, 14313, 41981, 975] ...`
- tokens: `['TU', ' M', 'EX', 'KU', ' MO', ' K', 'UAL', 'CH', 'IJ', 'CH', 'IJ', 'T', 'UK', ' T', 'LE', ' KI', ' IX', 'NAM', 'IK', 'IS', ' Y', 'AK', 'ATS', 'UN', 'P', 'IL', ' TL', 'ATL', 'AX', ' T', 'UT', 'UN', 'IL', ' K', 'UK', 'UL', 'IST', 'LI', ' COR', 'ON'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

**Gemma 4** — 43 tokens, round-trip ✅
- ids: `[91979, 162431, 82883, 17231, 751, 24414, 103651, 236863, 103651, 87300, 17827, 558, 1618, 76148, 34838, 102726, 19994, 2249, 895, 9978, 51961, 3743, 180793, 34147, 1375, 11319, 236917, 190862, 3743, 3334, 751, 17827, 4057, 4169, 22547, 24387, 1140, 7008, 3359, 3118] ...`
- tokens: `['TU', '▁MEX', 'KU', '▁MO', '▁K', 'UAL', 'CHI', 'J', 'CHI', 'JT', 'UK', '▁T', 'LE', '▁KI', '▁IX', 'NAM', 'IK', 'IS', '▁Y', 'AK', 'ATS', 'UN', 'PIL', '▁TL', 'AT', 'LA', 'X', '▁TUT', 'UN', 'IL', '▁K', 'UK', 'UL', 'IST', 'LI', '▁COR', 'ON', 'AV', 'IR', 'US'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[72014, 171942, 98320, 29814, 590, 19960, 2995, 68380, 151686, 66517, 18370, 350, 1351, 71442, 42350, 135040, 22551, 2297, 939, 12600, 46857, 3092, 60, 2912, 36022, 121776, 6512, 350, 2438, 3092, 2912, 590, 18370, 1920, 5709, 14833, 36040, 956, 7506, 3516] ...`
- tokens: `['TU', 'ĠMEX', 'KU', 'ĠMO', 'ĠK', 'UAL', 'CH', 'IJ', 'CHI', 'JT', 'UK', 'ĠT', 'LE', 'ĠKI', 'ĠIX', 'NAM', 'IK', 'IS', 'ĠY', 'AK', 'ATS', 'UN', 'P', 'IL', 'ĠTL', 'ATL', 'AX', 'ĠT', 'UT', 'UN', 'IL', 'ĠK', 'UK', 'UL', 'IST', 'LI', 'ĠCOR', 'ON', 'AV', 'IR'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

**Mistral Large 3** — 50 tokens, round-trip ❌
- ids: `[1084, 128309, 1088, 1075, 11458, 13257, 96422, 7247, 1073, 1074, 7247, 1073, 1074, 1084, 35960, 1084, 3561, 1075, 3022, 1088, 3251, 13460, 1075, 6673, 1089, 26039, 3313, 1083, 8929, 5119, 1076, 35570, 3313, 10265, 32225, 5489, 8929, 9387, 1075, 35960] ...`
- tokens: `['T', 'UME', 'X', 'K', 'UM', 'OK', 'UAL', 'CH', 'I', 'J', 'CH', 'I', 'J', 'T', 'UK', 'T', 'LE', 'K', 'II', 'X', 'NA', 'MI', 'K', 'IS', 'Y', 'AK', 'AT', 'S', 'UN', 'PI', 'L', 'TL', 'AT', 'LA', 'XT', 'UT', 'UN', 'IL', 'K', 'UK'] ...`
- decoded: `TUMEXKUMOKUALCHIJCHIJTUKTLEKIIXNAMIKISYAKATSUNPILTLATLAXTUTUNILKUKULISTLICORONAVIRUSCOVI`

**Qwen3.8** — 46 tokens, round-trip ✅
- ids: `[95177, 380, 3152, 221265, 11090, 710, 15902, 2080, 74063, 2080, 74063, 51, 23762, 345, 841, 189164, 38397, 222716, 27629, 1580, 783, 11568, 47459, 1797, 47, 1655, 28648, 802, 43, 2860, 203380, 1797, 1655, 710, 23762, 1059, 3718, 17982, 25619, 691] ...`
- tokens: `['TU', 'ĠM', 'EX', 'KU', 'ĠMO', 'ĠK', 'UAL', 'CH', 'IJ', 'CH', 'IJ', 'T', 'UK', 'ĠT', 'LE', 'ĠKI', 'ĠIX', 'NAM', 'IK', 'IS', 'ĠY', 'AK', 'ATS', 'UN', 'P', 'IL', 'ĠTL', 'AT', 'L', 'AX', 'ĠTUT', 'UN', 'IL', 'ĠK', 'UK', 'UL', 'IST', 'LI', 'ĠCOR', 'ON'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

**DeepSeek-V4-Flash** — 48 tokens, round-trip ✅
- ids: `[82469, 373, 9022, 92035, 15502, 657, 47778, 5087, 53332, 5087, 53332, 54, 20022, 330, 4392, 107993, 38935, 3794, 16004, 45, 2907, 894, 20390, 70258, 6901, 50, 5868, 61031, 2063, 11318, 58, 330, 4713, 6901, 5868, 657, 20022, 7975, 10753, 34833] ...`
- tokens: `['TU', 'ĠM', 'EX', 'KU', 'ĠMO', 'ĠK', 'UAL', 'CH', 'IJ', 'CH', 'IJ', 'T', 'UK', 'ĠT', 'LE', 'ĠKI', 'ĠIX', 'NA', 'MI', 'K', 'IS', 'ĠY', 'AK', 'ATS', 'UN', 'P', 'IL', 'ĠTL', 'AT', 'LA', 'X', 'ĠT', 'UT', 'UN', 'IL', 'ĠK', 'UK', 'UL', 'IST', 'LI'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

**GLM-5.2** — 50 tokens, round-trip ✅
- ids: `[97748, 386, 3257, 42, 52, 11413, 730, 16369, 2149, 76077, 2149, 76077, 51, 24463, 350, 867, 730, 40, 39497, 45, 1402, 28461, 1637, 809, 11901, 48794, 1861, 47, 1715, 29503, 828, 43, 2954, 350, 1381, 1861, 1715, 730, 24463, 1094] ...`
- tokens: `['TU', 'ĠM', 'EX', 'K', 'U', 'ĠMO', 'ĠK', 'UAL', 'CH', 'IJ', 'CH', 'IJ', 'T', 'UK', 'ĠT', 'LE', 'ĠK', 'I', 'ĠIX', 'N', 'AM', 'IK', 'IS', 'ĠY', 'AK', 'ATS', 'UN', 'P', 'IL', 'ĠTL', 'AT', 'L', 'AX', 'ĠT', 'UT', 'UN', 'IL', 'ĠK', 'UK', 'UL'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

**Kimi K2.6** — 47 tokens, round-trip ✅
- ids: `[88167, 456, 3891, 100000, 17037, 1040, 28260, 3208, 92466, 3208, 92466, 51, 33769, 377, 1443, 1040, 40, 57441, 90812, 39122, 2448, 1141, 15958, 61639, 2751, 47, 2251, 56574, 155433, 5526, 377, 2185, 2751, 2251, 1040, 33769, 1647, 5866, 31650, 49603] ...`
- tokens: `['TU', 'ĠM', 'EX', 'KU', 'ĠMO', 'ĠK', 'UAL', 'CH', 'IJ', 'CH', 'IJ', 'T', 'UK', 'ĠT', 'LE', 'ĠK', 'I', 'ĠIX', 'NAM', 'IK', 'IS', 'ĠY', 'AK', 'ATS', 'UN', 'P', 'IL', 'ĠTL', 'ATL', 'AX', 'ĠT', 'UT', 'UN', 'IL', 'ĠK', 'UK', 'UL', 'IST', 'LI', 'ĠCOR'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

**NLLB-200** — 51 tokens, round-trip ❌
- ids: `[12890, 61379, 248747, 142072, 37614, 74644, 7830, 39601, 248101, 248194, 39601, 248101, 248194, 248102, 47085, 109, 25170, 183857, 77869, 248098, 10225, 30092, 8116, 198, 33854, 43, 248137, 17340, 248167, 15544, 154118, 43, 12355, 248747, 12890, 248102, 17340, 15544, 98, 47085] ...`
- tokens: `['▁TU', '▁ME', 'X', 'KU', '▁MO', '▁KU', 'AL', 'CH', 'I', 'J', 'CH', 'I', 'J', 'T', 'UK', '▁T', 'LE', '▁KI', '▁IX', 'N', 'AM', 'IK', 'IS', '▁Y', 'AK', 'AT', 'S', 'UN', 'P', 'IL', '▁TL', 'AT', 'LA', 'X', '▁TU', 'T', 'UN', 'IL', '▁K', 'UK'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[87, 88, 35, 80, 72, 91, 78, 88, 35, 80, 82, 35, 78, 88, 68, 79, 70, 75, 76, 77, 70, 75, 76, 77, 87, 88, 78, 35, 87, 79, 72, 35, 78, 76, 35, 76, 91, 81, 68, 80] ...`
- tokens: `['T', 'U', ' ', 'M', 'E', 'X', 'K', 'U', ' ', 'M', 'O', ' ', 'K', 'U', 'A', 'L', 'C', 'H', 'I', 'J', 'C', 'H', 'I', 'J', 'T', 'U', 'K', ' ', 'T', 'L', 'E', ' ', 'K', 'I', ' ', 'I', 'X', 'N', 'A', 'M'] ...`
- decoded: `TU MEXKU MO KUALCHIJCHIJTUK TLE KI IXNAMIKIS YAKATSUNPIL TLATLAX TUTUNIL KUKULISTLI CORONAVIRUS COVI…`

---
### tqt — Xinulajgsípij Totonaco

**Source text (first 100 chars):**
> TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…

**Tachiwin (ours)** — 42 tokens, round-trip ✅
- ids: `[2903, 324, 320, 2917, 4368, 1409, 13104, 337, 327, 1517, 2903, 324, 320, 2917, 4368, 1409, 13104, 337, 327, 1517, 1022, 26365, 1144, 3433, 894, 2434, 1092, 957, 366, 782, 1332, 2701, 819, 1271, 970, 1549, 599, 35663, 3923, 17753] ...`
- tokens: `['TA', 'K', 'G', 'OS', 'LI', 'ĠL', 'UK', 'X', 'N', 'IN', 'TA', 'K', 'G', 'OS', 'LI', 'ĠL', 'UK', 'X', 'N', 'IN', 'ĠT', 'Ġsa', 'uanĠ', 'lakg', 'mak', 'gan', ',Ġm', 'atĠ', 'u', 'aĠk', 'alak', 'chik', 'niĠ', 'lh', 'aĠch', 'uu', 'aj', 'ĠSanĠ', 'PedroĠ', 'Pet'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

**GPT-2** — 49 tokens, round-trip ✅
- ids: `[5603, 42, 38, 2640, 31271, 406, 15039, 55, 45, 1268, 5603, 42, 38, 2640, 31271, 406, 15039, 55, 45, 1268, 309, 473, 7258, 300, 461, 39870, 461, 1030, 11, 2603, 334, 64, 479, 282, 461, 354, 1134, 8461, 300, 3099] ...`
- tokens: `['TA', 'K', 'G', 'OS', 'LI', 'ĠL', 'UK', 'X', 'N', 'IN', 'TA', 'K', 'G', 'OS', 'LI', 'ĠL', 'UK', 'X', 'N', 'IN', 'ĠT', 'Ġsa', 'uan', 'Ġl', 'ak', 'gm', 'ak', 'gan', ',', 'Ġmat', 'Ġu', 'a', 'Ġk', 'al', 'ak', 'ch', 'ik', 'ni', 'Ġl', 'ha'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 45 tokens, round-trip ✅
- ids: `[51, 12173, 38, 3204, 19046, 445, 25554, 55, 45, 3301, 12173, 38, 3204, 19046, 445, 25554, 55, 45, 691, 350, 829, 10602, 94786, 27278, 587, 30528, 11, 5634, 46659, 36454, 587, 331, 1609, 7907, 326, 4317, 523, 31172, 1662, 5960] ...`
- tokens: `['T', 'AK', 'G', 'OS', 'LI', ' L', 'UK', 'X', 'N', 'INT', 'AK', 'G', 'OS', 'LI', ' L', 'UK', 'X', 'N', 'IN', ' T', ' sa', 'uan', ' lak', 'gm', 'ak', 'gan', ',', ' mat', ' ua', ' kal', 'ak', 'ch', 'ik', 'ni', ' l', 'ha', ' ch', 'uu', 'aj', ' San'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

**GPT-4o / GPT-5.x (o200k_base)** — 42 tokens, round-trip ✅
- ids: `[10227, 55659, 3360, 14313, 451, 25071, 152640, 7154, 14587, 38, 3360, 14313, 451, 25071, 152640, 965, 353, 10366, 270, 20309, 70, 13203, 5976, 11, 2450, 15569, 9933, 422, 332, 507, 1906, 305, 1716, 549, 9084, 1255, 6610, 35932, 12824, 75] ...`
- tokens: `['TA', 'KG', 'OS', 'LI', ' L', 'UK', 'XN', 'INT', 'AK', 'G', 'OS', 'LI', ' L', 'UK', 'XN', 'IN', ' T', ' sau', 'an', ' lak', 'g', 'mak', 'gan', ',', ' mat', ' ua', ' kal', 'ak', 'ch', 'ik', 'ni', ' l', 'ha', ' ch', 'uu', 'aj', ' San', ' Pedro', ' Pet', 'l'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

**Gemma 4** — 43 tokens, round-trip ✅
- ids: `[8121, 61655, 3354, 22547, 639, 17827, 236917, 236797, 7253, 9978, 236823, 3354, 22547, 639, 17827, 236917, 236797, 1204, 558, 7127, 508, 39030, 236759, 16891, 1444, 236764, 1756, 74606, 12128, 628, 138264, 3598, 537, 2118, 24822, 236756, 1196, 5054, 31309, 8805] ...`
- tokens: `['TA', 'KG', 'OS', 'LI', '▁L', 'UK', 'X', 'N', 'INT', 'AK', 'G', 'OS', 'LI', '▁L', 'UK', 'X', 'N', 'IN', '▁T', '▁sau', 'an', '▁lak', 'g', 'mak', 'gan', ',', '▁mat', '▁ua', '▁kal', 'ak', 'chik', 'ni', '▁l', 'ha', '▁chu', 'u', 'aj', '▁San', '▁Pedro', '▁Pet'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

**Meta Muse Glimmer** — 41 tokens, round-trip ✅
- ids: `[9225, 48554, 3154, 14833, 432, 18370, 144777, 7358, 12600, 51, 3154, 14833, 432, 18370, 144777, 952, 350, 6123, 270, 37304, 83, 12832, 5944, 24, 2215, 48516, 11048, 447, 177833, 1690, 311, 2200, 16940, 97, 993, 6782, 33525, 9686, 88, 15402] ...`
- tokens: `['TA', 'KG', 'OS', 'LI', 'ĠL', 'UK', 'XN', 'INT', 'AK', 'G', 'OS', 'LI', 'ĠL', 'UK', 'XN', 'IN', 'ĠT', 'Ġsau', 'an', 'Ġlak', 'g', 'mak', 'gan', ',', 'Ġmat', 'Ġua', 'Ġkal', 'ak', 'chik', 'ni', 'Ġl', 'ha', 'Ġchu', 'u', 'aj', 'ĠSan', 'ĠPedro', 'ĠPet', 'l', 'aco'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

**Mistral Large 3** — 40 tokens, round-trip ❌
- ids: `[12887, 99414, 6964, 1076, 9387, 35960, 1088, 1078, 3174, 12887, 99414, 6964, 1076, 9387, 35960, 1088, 1078, 18320, 1115, 111382, 50878, 1103, 26386, 2418, 1044, 7238, 42413, 90372, 1331, 1552, 38189, 1104, 1664, 47583, 2146, 24619, 113263, 42054, 1108, 15467]`
- tokens: `['TA', 'KG', 'OS', 'L', 'IL', 'UK', 'X', 'N', 'IN', 'TA', 'KG', 'OS', 'L', 'IL', 'UK', 'X', 'N', 'INT', 's', 'auan', 'lak', 'g', 'mak', 'gan', ',', 'mat', 'uak', 'alak', 'ch', 'ik', 'nil', 'h', 'ach', 'uu', 'aj', 'San', 'Pedro', 'Pet', 'l', 'aco']`
- decoded: `TAKGOSLILUKXNINTAKGOSLILUKXNINTsauanlakgmakgan,matuakalakchiknilhachuuajSanPedroPetlaco`

**Qwen3.8** — 45 tokens, round-trip ✅
- ids: `[51, 11568, 38, 3026, 17982, 436, 23762, 55, 45, 3118, 11568, 38, 3026, 17982, 436, 23762, 55, 45, 669, 345, 796, 10077, 90456, 25351, 570, 28468, 11, 5344, 44042, 34183, 570, 329, 1524, 7505, 324, 4084, 509, 29088, 1573, 5655] ...`
- tokens: `['T', 'AK', 'G', 'OS', 'LI', 'ĠL', 'UK', 'X', 'N', 'INT', 'AK', 'G', 'OS', 'LI', 'ĠL', 'UK', 'X', 'N', 'IN', 'ĠT', 'Ġsa', 'uan', 'Ġlak', 'gm', 'ak', 'gan', ',', 'Ġmat', 'Ġua', 'Ġkal', 'ak', 'ch', 'ik', 'ni', 'Ġl', 'ha', 'Ġch', 'uu', 'aj', 'ĠSan'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

**DeepSeek-V4-Flash** — 43 tokens, round-trip ✅
- ids: `[12061, 61140, 4687, 34833, 462, 20022, 61900, 1922, 12061, 61140, 4687, 34833, 462, 20022, 61900, 1922, 330, 826, 7243, 92198, 66534, 480, 1508, 14, 1781, 549, 67, 25704, 480, 348, 635, 5787, 314, 4059, 537, 34538, 1587, 6935, 41501, 10268] ...`
- tokens: `['TA', 'KG', 'OS', 'LI', 'ĠL', 'UK', 'XN', 'IN', 'TA', 'KG', 'OS', 'LI', 'ĠL', 'UK', 'XN', 'IN', 'ĠT', 'Ġsa', 'uan', 'Ġlak', 'gm', 'ak', 'gan', ',', 'Ġmat', 'Ġu', 'a', 'Ġkal', 'ak', 'ch', 'ik', 'ni', 'Ġl', 'ha', 'Ġch', 'uu', 'aj', 'ĠSan', 'ĠPedro', 'ĠPet'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

**GLM-5.2** — 45 tokens, round-trip ✅
- ids: `[51, 11901, 38, 3126, 18506, 444, 24463, 55, 45, 3221, 11901, 38, 3126, 18506, 444, 24463, 55, 45, 687, 350, 822, 10381, 92899, 26105, 585, 29319, 11, 5517, 45290, 35179, 585, 331, 1579, 7751, 326, 4223, 521, 29955, 1630, 5836] ...`
- tokens: `['T', 'AK', 'G', 'OS', 'LI', 'ĠL', 'UK', 'X', 'N', 'INT', 'AK', 'G', 'OS', 'LI', 'ĠL', 'UK', 'X', 'N', 'IN', 'ĠT', 'Ġsa', 'uan', 'Ġlak', 'gm', 'ak', 'gan', ',', 'Ġmat', 'Ġua', 'Ġkal', 'ak', 'ch', 'ik', 'ni', 'Ġl', 'ha', 'Ġch', 'uu', 'aj', 'ĠSan'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[51, 15958, 38, 4110, 31650, 547, 33769, 116819, 4446, 15958, 38, 4110, 31650, 547, 33769, 116819, 890, 377, 15271, 279, 111150, 24256, 732, 8122, 11, 3271, 105594, 36757, 732, 409, 2046, 8746, 340, 4581, 650, 46440, 2835, 9060, 75666, 13978] ...`
- tokens: `['T', 'AK', 'G', 'OS', 'LI', 'ĠL', 'UK', 'XN', 'INT', 'AK', 'G', 'OS', 'LI', 'ĠL', 'UK', 'XN', 'IN', 'ĠT', 'Ġsau', 'an', 'Ġlak', 'gm', 'ak', 'gan', ',', 'Ġmat', 'Ġua', 'Ġkal', 'ak', 'ch', 'ik', 'ni', 'Ġl', 'ha', 'Ġch', 'uu', 'aj', 'ĠSan', 'ĠPedro', 'ĠPet'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

**NLLB-200** — 42 tokens, round-trip ❌
- ids: `[109, 33854, 248222, 6642, 61719, 28113, 248152, 248747, 248098, 44, 15324, 248152, 248222, 6642, 61719, 28113, 248152, 248747, 248098, 44, 109, 5565, 4, 4732, 248073, 4444, 875, 248079, 601, 1704, 129280, 8012, 240, 168514, 1514, 71830, 6828, 27849, 3849, 15] ...`
- tokens: `['▁T', 'AK', 'G', 'OS', 'LI', '▁LU', 'K', 'X', 'N', 'IN', 'TA', 'K', 'G', 'OS', 'LI', '▁LU', 'K', 'X', 'N', 'IN', '▁T', '▁sau', 'an', '▁lak', 'g', 'mak', 'gan', ',', '▁mat', '▁ua', '▁kalak', 'chik', 'ni', '▁lha', '▁chu', 'uaj', '▁San', '▁Pedro', '▁Pet', 'la'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[87, 68, 78, 74, 82, 86, 79, 76, 35, 79, 88, 78, 91, 81, 76, 81, 87, 68, 78, 74, 82, 86, 79, 76, 35, 79, 88, 78, 91, 81, 76, 81, 35, 87, 35, 118, 100, 120, 100, 113] ...`
- tokens: `['T', 'A', 'K', 'G', 'O', 'S', 'L', 'I', ' ', 'L', 'U', 'K', 'X', 'N', 'I', 'N', 'T', 'A', 'K', 'G', 'O', 'S', 'L', 'I', ' ', 'L', 'U', 'K', 'X', 'N', 'I', 'N', ' ', 'T', ' ', 's', 'a', 'u', 'a', 'n'] ...`
- decoded: `TAKGOSLI LUKXNINTAKGOSLI LUKXNIN T sauan lakgmakgan, mat ua kalakchikni lha chuuaj San Pedro Petlaco…`

---
### top — Lichiwin Tutunaku, Tutunakú

**Source text (first 100 chars):**
> ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…

**Tachiwin (ours)** — 25 tokens, round-trip ✅
- ids: `[61788, 43373, 549, 9671, 21376, 653, 11291, 17897, 7991, 1380, 9116, 3384, 14039, 11942, 780, 2945, 562, 780, 3925, 14405, 14039, 1976, 61304, 912, 38085]`
- tokens: `['ixlak', 'kaxtlawan', 'an', 'ÃŃnĠt', 'apakgsit', 'Ġx', 'alip', 'ulatamat', 'ni,Ġ', 'lat', 'aĠkit', 'sisĠ', 'pux', 'amĠw', 'ati', 'yaĠn', 'at', 'ati', 'yan', 'ikanĠ', 'pux', 'amak', 'awĠx', 'lak', 'aâĢ¦']`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

**GPT-2** — 43 tokens, round-trip ✅
- ids: `[844, 75, 461, 4914, 742, 6270, 27870, 39588, 9814, 461, 14542, 270, 2124, 282, 541, 377, 265, 321, 265, 8461, 11, 300, 1045, 19183, 271, 279, 2821, 321, 4383, 21008, 34664, 7246, 4121, 49894, 279, 2821, 321, 461, 707, 2124] ...`
- tokens: `['ix', 'l', 'ak', 'ka', 'xt', 'law', 'anan', 'ÃŃn', 'Ġtap', 'ak', 'gs', 'it', 'Ġx', 'al', 'ip', 'ul', 'at', 'am', 'at', 'ni', ',', 'Ġl', 'ata', 'Ġkits', 'is', 'Ġp', 'ux', 'am', 'Ġwat', 'iya', 'Ġnat', 'ati', 'yan', 'ikan', 'Ġp', 'ux', 'am', 'ak', 'aw', 'Ġx'] ...`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 42 tokens, round-trip ✅
- ids: `[953, 75, 31141, 710, 11805, 675, 29718, 25196, 15596, 587, 5981, 275, 865, 278, 575, 360, 266, 43011, 7907, 11, 326, 460, 32596, 285, 281, 2249, 309, 289, 9491, 7911, 18050, 9491, 8503, 23014, 281, 2249, 309, 587, 675, 34108] ...`
- tokens: `['ix', 'l', 'akk', 'ax', 'tl', 'aw', 'anan', 'ín', ' tap', 'ak', 'gs', 'it', ' x', 'al', 'ip', 'ul', 'at', 'amat', 'ni', ',', ' l', 'ata', ' kits', 'is', ' p', 'ux', 'am', ' w', 'ati', 'ya', ' nat', 'ati', 'yan', 'ikan', ' p', 'ux', 'am', 'ak', 'aw', ' xl'] ...`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

**GPT-4o / GPT-5.x (o200k_base)** — 35 tokens, round-trip ✅
- ids: `[1128, 42836, 1854, 711, 28474, 19035, 7327, 12909, 422, 9233, 278, 192780, 488, 55415, 16873, 1906, 11, 72680, 40220, 276, 155717, 313, 286, 3009, 2090, 12777, 3009, 10134, 9625, 155717, 36855, 1134, 62100, 3578, 1131]`
- tokens: `['ix', 'lak', 'ka', 'xt', 'law', 'anan', 'ín', ' tap', 'ak', 'gs', 'it', ' xal', 'ip', 'ulat', 'amat', 'ni', ',', ' lata', ' kits', 'is', ' pux', 'am', ' w', 'ati', 'ya', ' nat', 'ati', 'yan', 'ikan', ' pux', 'amak', 'aw', ' xl', 'aka', '…']`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

**Gemma 4** — 35 tokens, round-trip ✅
- ids: `[1205, 28950, 2339, 903, 13458, 17822, 7893, 11752, 628, 6174, 509, 1123, 514, 760, 68597, 21463, 3598, 236764, 85075, 34332, 511, 215422, 546, 515, 190318, 2823, 1625, 8669, 7110, 215422, 59258, 1348, 59801, 6238, 237064]`
- tokens: `['ix', 'lak', 'ka', 'xt', 'law', 'anan', 'ín', '▁tap', 'ak', 'gs', 'it', '▁x', 'al', 'ip', 'ulat', 'amat', 'ni', ',', '▁lata', '▁kits', 'is', '▁pux', 'am', '▁w', 'atiya', '▁nat', 'ati', 'yan', 'ikan', '▁pux', 'amak', 'aw', '▁xl', 'aka', '…']`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

**Meta Muse Glimmer** — 37 tokens, round-trip ✅
- ids: `[1057, 30041, 1817, 483, 39075, 12815, 5757, 17531, 447, 2489, 283, 831, 278, 607, 55635, 17567, 1690, 24, 41554, 74943, 280, 276, 2249, 316, 10525, 14835, 16210, 265, 71039, 5345, 276, 2249, 57457, 1269, 58732, 8187, 1456]`
- tokens: `['ix', 'lak', 'ka', 'xt', 'law', 'anan', 'ÃŃn', 'Ġtap', 'ak', 'gs', 'it', 'Ġx', 'al', 'ip', 'ulat', 'amat', 'ni', ',', 'Ġlata', 'Ġkits', 'is', 'Ġp', 'ux', 'am', 'Ġwat', 'iya', 'Ġnat', 'at', 'iyan', 'ikan', 'Ġp', 'ux', 'amak', 'aw', 'Ġxl', 'aka', 'âĢ¦']`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

**Mistral Large 3** — 38 tokens, round-trip ❌
- ids: `[2111, 50878, 3002, 1637, 101037, 1237, 1684, 1466, 1489, 6735, 1276, 1120, 1279, 1586, 53720, 35687, 2729, 1044, 12902, 1489, 2383, 5818, 2428, 1325, 1119, 3888, 10978, 1269, 3888, 10978, 7842, 1112, 2428, 1325, 1489, 3026, 35871, 10100]`
- tokens: `['ix', 'lak', 'ka', 'xt', 'lawanan', 'í', 'nt', 'ap', 'ak', 'gs', 'it', 'x', 'al', 'ip', 'ulat', 'amat', 'ni', ',', 'lat', 'ak', 'its', 'isp', 'ux', 'am', 'w', 'ati', 'yan', 'at', 'ati', 'yan', 'ikan', 'p', 'ux', 'am', 'ak', 'aw', 'xl', 'aka']`
- decoded: `ixlakkaxtlawananíntapakgsitxalipulatamatni,latakitsispuxamwatiyanatatiyanikanpuxamakawxlaka`

**Qwen3.8** — 39 tokens, round-trip ✅
- ids: `[911, 75, 29057, 686, 11212, 654, 27683, 23456, 14795, 570, 5676, 275, 830, 278, 558, 184344, 40529, 7505, 11, 161816, 30459, 284, 280, 2131, 308, 288, 9031, 7509, 17064, 9031, 8080, 21534, 280, 2131, 244841, 654, 31915, 12949, 1873]`
- tokens: `['ix', 'l', 'akk', 'ax', 'tl', 'aw', 'anan', 'ÃŃn', 'Ġtap', 'ak', 'gs', 'it', 'Ġx', 'al', 'ip', 'ulat', 'amat', 'ni', ',', 'Ġlata', 'Ġkits', 'is', 'Ġp', 'ux', 'am', 'Ġw', 'ati', 'ya', 'Ġnat', 'ati', 'yan', 'ikan', 'Ġp', 'ux', 'amak', 'aw', 'Ġxl', 'aka', 'âĢ¦']`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

**DeepSeek-V4-Flash** — 41 tokens, round-trip ✅
- ids: `[1423, 32710, 3332, 829, 78, 16370, 276, 10390, 19171, 480, 9848, 279, 1527, 282, 632, 89455, 55962, 5787, 14, 122369, 56432, 278, 280, 3269, 356, 281, 6746, 4789, 29817, 6746, 12098, 8437, 280, 3269, 356, 480, 1649, 1527, 78, 10118] ...`
- tokens: `['ix', 'lak', 'ka', 'xt', 'l', 'awan', 'an', 'ÃŃn', 'Ġtap', 'ak', 'gs', 'it', 'Ġx', 'al', 'ip', 'ulat', 'amat', 'ni', ',', 'Ġlata', 'Ġkits', 'is', 'Ġp', 'ux', 'am', 'Ġw', 'ati', 'ya', 'Ġnat', 'ati', 'yan', 'ikan', 'Ġp', 'ux', 'am', 'ak', 'aw', 'Ġx', 'l', 'aka'] ...`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

**GLM-5.2** — 40 tokens, round-trip ✅
- ids: `[941, 75, 29924, 706, 11539, 672, 28517, 24148, 15227, 585, 5857, 275, 856, 278, 573, 144909, 41675, 7751, 11, 145194, 31365, 285, 281, 2200, 309, 289, 9304, 7755, 17563, 9304, 8338, 22167, 281, 2200, 309, 585, 672, 32851, 13326, 1940]`
- tokens: `['ix', 'l', 'akk', 'ax', 'tl', 'aw', 'anan', 'ÃŃn', 'Ġtap', 'ak', 'gs', 'it', 'Ġx', 'al', 'ip', 'ulat', 'amat', 'ni', ',', 'Ġlata', 'Ġkits', 'is', 'Ġp', 'ux', 'am', 'Ġw', 'ati', 'ya', 'Ġnat', 'ati', 'yan', 'ikan', 'Ġp', 'ux', 'am', 'ak', 'aw', 'Ġxl', 'aka', 'âĢ¦']`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

**Kimi K2.6** — 41 tokens, round-trip ✅
- ids: `[1274, 75, 59686, 1099, 13941, 26322, 279, 34752, 21594, 732, 2554, 277, 1288, 283, 699, 405, 266, 86497, 8746, 11, 340, 663, 37424, 289, 286, 3171, 336, 13527, 19605, 5337, 266, 90822, 26056, 286, 3171, 336, 732, 1039, 73897, 16528] ...`
- tokens: `['ix', 'l', 'akk', 'ax', 'tl', 'awan', 'an', 'ÃŃn', 'Ġtap', 'ak', 'gs', 'it', 'Ġx', 'al', 'ip', 'ul', 'at', 'amat', 'ni', ',', 'Ġl', 'ata', 'Ġkits', 'is', 'Ġp', 'ux', 'am', 'Ġwat', 'iya', 'Ġnat', 'at', 'iyan', 'ikan', 'Ġp', 'ux', 'am', 'ak', 'aw', 'Ġxl', 'aka'] ...`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

**NLLB-200** — 33 tokens, round-trip ❌
- ids: `[28493, 1626, 162, 3993, 177310, 1621, 184460, 248073, 8287, 397, 739, 248077, 11550, 5796, 240, 248079, 26912, 183098, 21, 1350, 37872, 36701, 115, 2473, 244, 1067, 1967, 1350, 37872, 28365, 397, 3433, 284]`
- tokens: `['▁ix', 'lak', 'ka', 'xt', 'lawanan', 'ín', '▁tapak', 'g', 'sit', '▁x', 'ali', 'p', 'ulat', 'amat', 'ni', ',', '▁lata', '▁kits', 'is', '▁pu', 'xam', '▁wati', 'ya', '▁nat', 'ati', 'yan', 'ikan', '▁pu', 'xam', 'akaw', '▁x', 'laka', '...']`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

**ByT5 (pure byte-level)** — 104 tokens, round-trip ✅
- ids: `[108, 123, 111, 100, 110, 110, 100, 123, 119, 111, 100, 122, 100, 113, 100, 113, 198, 176, 113, 35, 119, 100, 115, 100, 110, 106, 118, 108, 119, 35, 123, 100, 111, 108, 115, 120, 111, 100, 119, 100] ...`
- tokens: `['i', 'x', 'l', 'a', 'k', 'k', 'a', 'x', 't', 'l', 'a', 'w', 'a', 'n', 'a', 'n', 'Ã', '\xad', 'n', ' ', 't', 'a', 'p', 'a', 'k', 'g', 's', 'i', 't', ' ', 'x', 'a', 'l', 'i', 'p', 'u', 'l', 'a', 't', 'a'] ...`
- decoded: `ixlakkaxtlawananín tapakgsit xalipulatamatni, lata kitsis puxam watiya natatiyanikan puxamakaw xlaka…`

---
### tos — Totonaco

**Source text (first 100 chars):**
> Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…

**Tachiwin (ours)** — 28 tokens, round-trip ✅
- ids: `[337, 21194, 3292, 6992, 571, 6555, 8011, 552, 21787, 23491, 787, 18176, 26801, 894, 23491, 558, 30389, 740, 10521, 3419, 844, 580, 1139, 9192, 22665, 1099, 8665, 1506]`
- tokens: `['X', "ali'", 'akx', 'ilht', 'it', ':ĠN', 'akĠk', 'in', 'puk', 'galhtawakg', 'aĠs', 'nunĠ', 'tlanĠ', 'mak', 'galhtawakg', 'en', 'ankÃ¡nĠ', ';Ġ', 'masi', 'yuk', 'Ã¡nĠ', 'ti', 'pal', 'huw', 'aĠtak', 'ats', 'ÃŃn.', 'âĢ¦']`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

**GPT-2** — 46 tokens, round-trip ✅
- ids: `[55, 7344, 6, 461, 87, 346, 4352, 270, 25, 22255, 18967, 79, 2724, 13528, 4352, 707, 461, 4908, 3013, 403, 256, 9620, 285, 461, 13528, 4352, 707, 461, 5235, 962, 21162, 2162, 12422, 7745, 2724, 21162, 8171, 282, 13415, 10247] ...`
- tokens: `['X', 'ali', "'", 'ak', 'x', 'il', 'ht', 'it', ':', 'ĠNak', 'Ġkin', 'p', 'uk', 'gal', 'ht', 'aw', 'ak', 'ga', 'Ġsn', 'un', 'Ġt', 'lan', 'Ġm', 'ak', 'gal', 'ht', 'aw', 'ak', 'gen', 'ank', 'Ã¡n', 'Ġ;', 'Ġmas', 'iy', 'uk', 'Ã¡n', 'Ġtip', 'al', 'hu', 'wa'] ...`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 43 tokens, round-trip ✅
- ids: `[55, 8115, 6, 587, 87, 321, 427, 275, 25, 44329, 24890, 79, 3178, 16876, 427, 675, 587, 6885, 4224, 359, 259, 10946, 52016, 16876, 427, 675, 587, 4469, 1201, 11644, 2652, 9427, 16618, 3178, 11644, 11813, 278, 17156, 10196, 18608] ...`
- tokens: `['X', 'ali', "'", 'ak', 'x', 'il', 'ht', 'it', ':', ' Nak', ' kin', 'p', 'uk', 'gal', 'ht', 'aw', 'ak', 'ga', ' sn', 'un', ' t', 'lan', ' mak', 'gal', 'ht', 'aw', 'ak', 'gen', 'ank', 'án', ' ;', ' mas', 'iy', 'uk', 'án', ' tip', 'al', 'hu', 'wa', ' tak'] ...`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

**GPT-4o / GPT-5.x (o200k_base)** — 40 tokens, round-trip ✅
- ids: `[55, 3010, 154089, 87, 311, 470, 278, 25, 48440, 21114, 79, 1160, 8298, 470, 93520, 2225, 3967, 373, 260, 8068, 1902, 8298, 470, 93520, 2468, 1104, 3712, 4605, 2948, 3403, 1160, 3712, 10511, 280, 6916, 1708, 2188, 1838, 7327, 77051]`
- tokens: `['X', 'ali', "'ak", 'x', 'il', 'ht', 'it', ':', ' Nak', ' kin', 'p', 'uk', 'gal', 'ht', 'awak', 'ga', ' sn', 'un', ' t', 'lan', ' mak', 'gal', 'ht', 'awak', 'gen', 'ank', 'án', ' ;', ' mas', 'iy', 'uk', 'án', ' tip', 'al', 'hu', 'wa', ' tak', 'ats', 'ín', '.…']`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

**Gemma 4** — 41 tokens, round-trip ✅
- ids: `[236917, 3555, 236789, 628, 236781, 543, 613, 509, 236787, 35537, 12694, 236758, 1490, 8173, 613, 72839, 2169, 4801, 602, 494, 8558, 17216, 8173, 613, 72839, 2568, 1181, 3238, 2895, 520, 4166, 128783, 3238, 494, 4768, 9360, 3886, 2660, 2139, 7893] ...`
- tokens: `['X', 'ali', "'", 'ak', 'x', 'il', 'ht', 'it', ':', '▁Nak', '▁kin', 'p', 'uk', 'gal', 'ht', 'awak', 'ga', '▁sn', 'un', '▁t', 'lan', '▁mak', 'gal', 'ht', 'awak', 'gen', 'ank', 'án', '▁;', '▁m', 'asi', 'yuk', 'án', '▁t', 'ipal', 'hu', 'wa', '▁tak', 'ats', 'ín'] ...`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

**Meta Muse Glimmer** — 41 tokens, round-trip ✅
- ids: `[68, 3669, 19, 447, 100, 320, 467, 283, 38, 43163, 12782, 92, 1036, 7883, 467, 124539, 3041, 5730, 309, 260, 8558, 2782, 7883, 467, 124539, 2476, 1285, 2112, 2629, 287, 154365, 1036, 2112, 10398, 278, 9433, 2945, 2399, 2574, 5757] ...`
- tokens: `['X', 'ali', "'", 'ak', 'x', 'il', 'ht', 'it', ':', 'ĠNak', 'Ġkin', 'p', 'uk', 'gal', 'ht', 'awak', 'ga', 'Ġsn', 'un', 'Ġt', 'lan', 'Ġmak', 'gal', 'ht', 'awak', 'gen', 'ank', 'Ã¡n', 'Ġ;', 'Ġm', 'asiy', 'uk', 'Ã¡n', 'Ġtip', 'al', 'hu', 'wa', 'Ġtak', 'ats', 'ÃŃn'] ...`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

**Mistral Large 3** — 45 tokens, round-trip ❌
- ids: `[1088, 4077, 1039, 1489, 1120, 1318, 1478, 1276, 94507, 1489, 7533, 1112, 2699, 7048, 1478, 3026, 1489, 26829, 1110, 3458, 9355, 26386, 7048, 1478, 3026, 1489, 2793, 2395, 1225, 1110, 1059, 6650, 5077, 2699, 1225, 1684, 1586, 1279, 17279, 74361] ...`
- tokens: `['X', 'ali', "'", 'ak', 'x', 'il', 'ht', 'it', ':N', 'ak', 'kin', 'p', 'uk', 'gal', 'ht', 'aw', 'ak', 'gas', 'n', 'unt', 'lan', 'mak', 'gal', 'ht', 'aw', 'ak', 'gen', 'ank', 'á', 'n', ';', 'mas', 'iy', 'uk', 'á', 'nt', 'ip', 'al', 'hu', 'wat'] ...`
- decoded: `Xali'akxilhtit:Nakkinpukgalhtawakgasnuntlanmakgalhtawakgenankán;masiyukántipalhuwatakatsín.`

**Qwen3.8** — 42 tokens, round-trip ✅
- ids: `[55, 7705, 6, 570, 223365, 418, 275, 25, 41803, 23190, 79, 3001, 15987, 418, 654, 570, 6531, 3995, 354, 259, 10399, 49204, 15987, 418, 654, 570, 4229, 1140, 11062, 2502, 8970, 15742, 3001, 11062, 11220, 278, 16248, 9696, 17577, 1798] ...`
- tokens: `['X', 'ali', "'", 'ak', 'xil', 'ht', 'it', ':', 'ĠNak', 'Ġkin', 'p', 'uk', 'gal', 'ht', 'aw', 'ak', 'ga', 'Ġsn', 'un', 'Ġt', 'lan', 'Ġmak', 'gal', 'ht', 'aw', 'ak', 'gen', 'ank', 'Ã¡n', 'Ġ;', 'Ġmas', 'iy', 'uk', 'Ã¡n', 'Ġtip', 'al', 'hu', 'wa', 'Ġtak', 'ats'] ...`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

**DeepSeek-V4-Flash** — 43 tokens, round-trip ✅
- ids: `[58, 6457, 9, 480, 90, 321, 491, 279, 28, 38352, 8937, 82, 2104, 8970, 491, 115468, 3100, 6400, 371, 259, 16934, 39269, 8970, 491, 115468, 2536, 1981, 6339, 3749, 292, 7132, 91, 2104, 6339, 259, 7328, 13524, 5946, 10715, 2760] ...`
- tokens: `['X', 'ali', "'", 'ak', 'x', 'il', 'ht', 'it', ':', 'ĠNak', 'Ġkin', 'p', 'uk', 'gal', 'ht', 'awak', 'ga', 'Ġsn', 'un', 'Ġt', 'lan', 'Ġmak', 'gal', 'ht', 'awak', 'gen', 'ank', 'Ã¡n', 'Ġ;', 'Ġm', 'asi', 'y', 'uk', 'Ã¡n', 'Ġt', 'ipal', 'hu', 'wa', 'Ġtak', 'ats'] ...`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

**GLM-5.2** — 43 tokens, round-trip ✅
- ids: `[55, 7955, 6, 585, 87, 321, 426, 275, 25, 42983, 23871, 79, 3101, 16456, 426, 672, 585, 6743, 4131, 359, 259, 10710, 50583, 16456, 426, 672, 585, 4370, 1180, 11385, 2587, 9240, 16206, 3101, 11385, 11547, 278, 16722, 9986, 18088] ...`
- tokens: `['X', 'ali', "'", 'ak', 'x', 'il', 'ht', 'it', ':', 'ĠNak', 'Ġkin', 'p', 'uk', 'gal', 'ht', 'aw', 'ak', 'ga', 'Ġsn', 'un', 'Ġt', 'lan', 'Ġmak', 'gal', 'ht', 'aw', 'ak', 'gen', 'ank', 'Ã¡n', 'Ġ;', 'Ġmas', 'iy', 'uk', 'Ã¡n', 'Ġtip', 'al', 'hu', 'wa', 'Ġtak'] ...`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

**Kimi K2.6** — 42 tokens, round-trip ✅
- ids: `[55, 10967, 6, 732, 87, 334, 495, 277, 25, 78763, 12562, 79, 4756, 27155, 495, 157606, 4132, 5154, 445, 258, 12242, 53581, 27155, 495, 157606, 7070, 1730, 17352, 6876, 18313, 5769, 4756, 17352, 15672, 283, 22807, 14305, 47963, 2632, 34752] ...`
- tokens: `['X', 'ali', "'", 'ak', 'x', 'il', 'ht', 'it', ':', 'ĠNak', 'Ġkin', 'p', 'uk', 'gal', 'ht', 'awak', 'ga', 'Ġsn', 'un', 'Ġt', 'lan', 'Ġmak', 'gal', 'ht', 'awak', 'gen', 'ank', 'Ã¡n', 'Ġ;', 'Ġmas', 'iy', 'uk', 'Ã¡n', 'Ġtip', 'al', 'hu', 'wa', 'Ġtak', 'ats', 'ÃŃn'] ...`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

**NLLB-200** — 37 tokens, round-trip ❌
- ids: `[1158, 739, 248116, 31, 55287, 1453, 36, 248144, 10128, 4140, 46865, 3670, 67808, 3301, 68, 11283, 24, 174448, 732, 3670, 67808, 3301, 1434, 1699, 856, 83175, 29167, 248078, 101, 856, 12345, 41, 39237, 1102, 1092, 1621, 2304]`
- tokens: `['▁X', 'ali', "'", 'ak', 'xil', 'ht', 'it', ':', '▁Nak', '▁kin', 'puk', 'gal', 'hta', 'wak', 'ga', '▁sn', 'un', '▁tlan', '▁mak', 'gal', 'hta', 'wak', 'gen', 'ank', 'án', '▁;', '▁masi', 'y', 'uk', 'án', '▁tip', 'al', 'huwa', '▁tak', 'ats', 'ín', '....']`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

**ByT5 (pure byte-level)** — 106 tokens, round-trip ✅
- ids: `[91, 100, 111, 108, 42, 100, 110, 123, 108, 111, 107, 119, 108, 119, 61, 35, 81, 100, 110, 35, 110, 108, 113, 115, 120, 110, 106, 100, 111, 107, 119, 100, 122, 100, 110, 106, 100, 35, 118, 113] ...`
- tokens: `['X', 'a', 'l', 'i', "'", 'a', 'k', 'x', 'i', 'l', 'h', 't', 'i', 't', ':', ' ', 'N', 'a', 'k', ' ', 'k', 'i', 'n', 'p', 'u', 'k', 'g', 'a', 'l', 'h', 't', 'a', 'w', 'a', 'k', 'g', 'a', ' ', 's', 'n'] ...`
- decoded: `Xali'akxilhtit: Nak kinpukgalhtawakga snun tlan makgalhtawakgenankán ; masiyukán tipalhuwa takatsín.…`

---
### trc — Xnaꞌánj nu̱ꞌ

**Source text (first 100 chars):**
> a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…

**Tachiwin (ours)** — 32 tokens, round-trip ✅
- ids: `[3093, 546, 4810, 46350, 4965, 26794, 5917, 13867, 12452, 36162, 1111, 5741, 48101, 2495, 823, 6367, 36509, 2928, 713, 2037, 549, 956, 28172, 2614, 638, 5015, 791, 16404, 1974, 33409, 7727, 1506]`
- tokens: `['a)Ġ', 'êŀĮ', 'Ng', 'oÌ±Ġch', 'rej', 'ĠguÌ±', 'chr', 'uÌ±j', 'ĠnejĠsij', 'ĠdÃłjĠg', 'Ã¹', 'chÃ¬', 'êŀĮĠnejĠsij', 'ĠêŀĮ', 'ng', 'oÌ±Ġk', 'onb', 'eni', 'o,Ġ', 'sig', 'an', 'Ã¯', 'ÌĤ', 'nj', 'Ġd', 'aêŀĮĠg', 'oêŀĮ', 'ngoÌ±', 'Ġnej', 'Ġkom', 'isi', 'âĢ¦']`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

**GPT-2** — 79 tokens, round-trip ✅
- ids: `[64, 8, 220, 166, 252, 234, 45, 2188, 136, 109, 442, 260, 73, 915, 136, 109, 354, 622, 136, 109, 73, 497, 73, 264, 2926, 288, 24247, 73, 308, 127, 117, 354, 127, 105, 166, 252, 234, 497, 73, 264] ...`
- tokens: `['a', ')', 'Ġ', 'ê', 'ŀ', 'Į', 'N', 'go', 'Ì', '±', 'Ġch', 're', 'j', 'Ġgu', 'Ì', '±', 'ch', 'ru', 'Ì', '±', 'j', 'Ġne', 'j', 'Ġs', 'ij', 'Ġd', 'Ãł', 'j', 'Ġg', 'Ã', '¹', 'ch', 'Ã', '¬', 'ê', 'ŀ', 'Į', 'Ġne', 'j', 'Ġs'] ...`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 70 tokens, round-trip ✅
- ids: `[64, 8, 8790, 252, 234, 45, 3427, 136, 109, 523, 265, 73, 1709, 136, 109, 331, 2739, 136, 109, 73, 841, 73, 274, 3251, 294, 6496, 73, 342, 15273, 331, 24439, 166, 252, 234, 841, 73, 274, 3251, 8790, 252] ...`
- tokens: `['a', ')', ' �', '�', '�', 'N', 'go', '�', '�', ' ch', 're', 'j', ' gu', '�', '�', 'ch', 'ru', '�', '�', 'j', ' ne', 'j', ' s', 'ij', ' d', 'à', 'j', ' g', 'ù', 'ch', 'ì', '�', '�', '�', ' ne', 'j', ' s', 'ij', ' �', '�'] ...`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

**GPT-4o / GPT-5.x (o200k_base)** — 61 tokens, round-trip ✅
- ids: `[64, 8, 1774, 252, 234, 157089, 136, 109, 549, 62792, 1704, 136, 109, 332, 1942, 136, 109, 73, 35681, 52071, 80111, 73, 329, 3702, 332, 3790, 166, 252, 234, 35681, 52071, 1774, 252, 234, 99829, 136, 109, 4638, 3128, 726] ...`
- tokens: `['a', ')', ' �', '�', '�', 'Ngo', '�', '�', ' ch', 'rej', ' gu', '�', '�', 'ch', 'ru', '�', '�', 'j', ' nej', ' sij', ' dà', 'j', ' g', 'ù', 'ch', 'ì', '�', '�', '�', ' nej', ' sij', ' �', '�', '�', 'ngo', '�', '�', ' kon', 'ben', 'io'] ...`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

**Gemma 4** — 49 tokens, round-trip ✅
- ids: `[236746, 236768, 236743, 243265, 236797, 1909, 244289, 677, 88544, 1533, 244289, 574, 816, 244289, 236804, 40025, 100408, 110652, 236804, 549, 237414, 574, 237241, 243265, 40025, 100408, 236743, 243265, 162391, 244289, 6451, 3976, 897, 236764, 503, 9660, 238527, 242238, 34601, 1776] ...`
- tokens: `['a', ')', '▁', 'ꞌ', 'N', 'go', '̱', '▁ch', 'rej', '▁gu', '̱', 'ch', 'ru', '̱', 'j', '▁nej', '▁sij', '▁dà', 'j', '▁g', 'ù', 'ch', 'ì', 'ꞌ', '▁nej', '▁sij', '▁', 'ꞌ', 'ngo', '̱', '▁kon', 'ben', 'io', ',', '▁s', 'igan', 'ï', '̂', 'nj', '▁da'] ...`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

**Meta Muse Glimmer** — 62 tokens, round-trip ✅
- ids: `[77, 21, 786, 252, 234, 58, 1561, 147, 122, 522, 57684, 2439, 147, 122, 334, 1441, 147, 122, 86, 28955, 96008, 109205, 86, 343, 2908, 334, 2077, 177, 252, 234, 28955, 96008, 786, 252, 234, 108814, 147, 122, 4165, 3290] ...`
- tokens: `['a', ')', 'Ġê', 'ŀ', 'Į', 'N', 'go', 'Ì', '±', 'Ġch', 'rej', 'Ġgu', 'Ì', '±', 'ch', 'ru', 'Ì', '±', 'j', 'Ġnej', 'Ġsij', 'ĠdÃł', 'j', 'Ġg', 'Ã¹', 'ch', 'Ã¬', 'ê', 'ŀ', 'Į', 'Ġnej', 'Ġsij', 'Ġê', 'ŀ', 'Į', 'ngo', 'Ì', '±', 'Ġkon', 'ben'] ...`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

**Mistral Large 3** — 34 tokens, round-trip ❌
- ids: `[1097, 1041, 1078, 2762, 1331, 91968, 1103, 2399, 1649, 51990, 6519, 15393, 1224, 1106, 1103, 1249, 1331, 1236, 1546, 6519, 2043, 1716, 98231, 3554, 1655, 34361, 14727, 1239, 26066, 43957, 1706, 118128, 8780, 6364]`
- tokens: `['a', ')', 'N', 'go', 'ch', 'rej', 'g', 'uch', 'ru', 'jne', 'js', 'ijd', 'à', 'j', 'g', 'ù', 'ch', 'ì', 'ne', 'js', 'ij', 'ng', 'okon', 'ben', 'io', ',s', 'igan', 'ï', 'nj', 'dag', 'ong', 'onej', 'kom', 'isi']`
- decoded: `a)Ngochrejguchrujnejsijdàjgùchìnejsijngokonbenio,siganïnjdagongonejkomisi`

**Qwen3.8** — 62 tokens, round-trip ✅
- ids: `[64, 8, 8356, 252, 234, 241774, 136, 109, 509, 194121, 1616, 136, 109, 329, 2585, 136, 109, 73, 155312, 211772, 191919, 73, 338, 14495, 329, 22796, 166, 252, 234, 155312, 211772, 8356, 252, 234, 68202, 136, 109, 16052, 7713, 789] ...`
- tokens: `['a', ')', 'Ġê', 'ŀ', 'Į', 'Ngo', 'Ì', '±', 'Ġch', 'rej', 'Ġgu', 'Ì', '±', 'ch', 'ru', 'Ì', '±', 'j', 'Ġnej', 'Ġsij', 'ĠdÃł', 'j', 'Ġg', 'Ã¹', 'ch', 'Ã¬', 'ê', 'ŀ', 'Į', 'Ġnej', 'Ġsij', 'Ġê', 'ŀ', 'Į', 'ngo', 'Ì', '±', 'Ġkon', 'ben', 'io'] ...`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

**DeepSeek-V4-Flash** — 64 tokens, round-trip ✅
- ids: `[67, 11, 2297, 255, 237, 48, 2710, 139, 112, 537, 266, 76, 1899, 139, 112, 348, 727, 139, 112, 76, 35355, 93663, 283, 3221, 76, 336, 8841, 348, 10910, 169, 255, 237, 35355, 93663, 2297, 255, 237, 127739, 139, 112] ...`
- tokens: `['a', ')', 'Ġê', 'ŀ', 'Į', 'N', 'go', 'Ì', '±', 'Ġch', 're', 'j', 'Ġgu', 'Ì', '±', 'ch', 'ru', 'Ì', '±', 'j', 'Ġnej', 'Ġsij', 'Ġd', 'Ãł', 'j', 'Ġg', 'Ã¹', 'ch', 'Ã¬', 'ê', 'ŀ', 'Į', 'Ġnej', 'Ġsij', 'Ġê', 'ŀ', 'Į', 'ngo', 'Ì', '±'] ...`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

**GLM-5.2** — 61 tokens, round-trip ✅
- ids: `[64, 8, 8619, 252, 234, 45, 3346, 151505, 521, 265, 73, 1675, 151505, 331, 2672, 151505, 73, 130135, 274, 3172, 294, 6362, 73, 342, 14914, 331, 23466, 166, 252, 234, 130135, 274, 3172, 8619, 252, 234, 70061, 151505, 16524, 7963] ...`
- tokens: `['a', ')', 'Ġê', 'ŀ', 'Į', 'N', 'go', 'Ì±', 'Ġch', 're', 'j', 'Ġgu', 'Ì±', 'ch', 'ru', 'Ì±', 'j', 'Ġnej', 'Ġs', 'ij', 'Ġd', 'Ãł', 'j', 'Ġg', 'Ã¹', 'ch', 'Ã¬', 'ê', 'ŀ', 'Į', 'Ġnej', 'Ġs', 'ij', 'Ġê', 'ŀ', 'Į', 'ngo', 'Ì±', 'Ġkon', 'ben'] ...`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

**Kimi K2.6** — 69 tokens, round-trip ✅
- ids: `[64, 8, 7707, 252, 234, 45, 3743, 136, 109, 650, 119930, 2607, 136, 109, 409, 3574, 136, 109, 73, 891, 73, 278, 3694, 304, 10615, 73, 365, 27055, 409, 25153, 166, 252, 234, 891, 73, 278, 3694, 7707, 252, 234] ...`
- tokens: `['a', ')', 'Ġê', 'ŀ', 'Į', 'N', 'go', 'Ì', '±', 'Ġch', 'rej', 'Ġgu', 'Ì', '±', 'ch', 'ru', 'Ì', '±', 'j', 'Ġne', 'j', 'Ġs', 'ij', 'Ġd', 'Ãł', 'j', 'Ġg', 'Ã¹', 'ch', 'Ã¬', 'ê', 'ŀ', 'Į', 'Ġne', 'j', 'Ġs', 'ij', 'Ġê', 'ŀ', 'Į'] ...`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

**NLLB-200** — 49 tokens, round-trip ❌
- ids: `[9, 248161, 248059, 252109, 248098, 562, 249052, 228, 20060, 1396, 249052, 65, 560, 249052, 248086, 20825, 219, 248086, 14887, 248086, 38, 248742, 69944, 252109, 20825, 219, 248086, 248059, 252109, 64768, 249052, 580, 10126, 248064, 248079, 1525, 4, 248654, 253256, 25511] ...`
- tokens: `['▁a', ')', '▁', 'ꞌ', 'N', 'go', '̱', '▁ch', 'rej', '▁gu', '̱', 'ch', 'ru', '̱', 'j', '▁nej', '▁si', 'j', '▁dà', 'j', '▁g', 'ù', 'chì', 'ꞌ', '▁nej', '▁si', 'j', '▁', 'ꞌ', 'ngo', '̱', '▁kon', 'beni', 'o', ',', '▁sig', 'an', 'ï', '̂', 'nj'] ...`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

**ByT5 (pure byte-level)** — 123 tokens, round-trip ✅
- ids: `[100, 44, 35, 237, 161, 143, 81, 106, 114, 207, 180, 35, 102, 107, 117, 104, 109, 35, 106, 120, 207, 180, 102, 107, 117, 120, 207, 180, 109, 35, 113, 104, 109, 35, 118, 108, 109, 35, 103, 198] ...`
- tokens: `['a', ')', ' ', 'ê', '\x9e', '\x8c', 'N', 'g', 'o', 'Ì', '±', ' ', 'c', 'h', 'r', 'e', 'j', ' ', 'g', 'u', 'Ì', '±', 'c', 'h', 'r', 'u', 'Ì', '±', 'j', ' ', 'n', 'e', 'j', ' ', 's', 'i', 'j', ' ', 'd', 'Ã'] ...`
- decoded: `a) ꞌNgo̱ chrej gu̱chru̱j nej sij dàj gùchìꞌ nej sij ꞌngo̱ konbenio, siganï̂nj daꞌ goꞌngo̱ nej komisi…`

---
### trs — Nânj Nï̀nꞌïn

**Source text (first 100 chars):**
> 21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…

**Tachiwin (ours)** — 43 tokens, round-trip ✅
- ids: `[2436, 1018, 12388, 1046, 2271, 320, 6946, 322, 783, 327, 7363, 322, 9179, 1018, 12388, 1046, 4934, 4368, 323, 39612, 2045, 3294, 29600, 41285, 787, 680, 3302, 599, 983, 914, 9557, 638, 11366, 1496, 12120, 11972, 783, 1226, 370, 9723] ...`
- tokens: `['21', 'ĠN', 'EJ', 'ĠS', 'AĠ', 'G', 'IR', 'I', "'Ġ", 'N', "I'", 'I', 'AJ', 'ĠN', 'EJ', 'ĠS', 'Ãį', 'LI', 'J', 'ĠIĠ', 'Hu', "aĠ'", 'ngoĠ', 'Duku', 'aĠs', 'unĠ', 'nik', 'aj', 'ĠÃ±', "u'", 'unj', 'Ġd', 'aran', "'Ġn", 'ejĠy', 'uman', "'Ġ", 'manĠ', 'y', 'umi'] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

**GPT-2** — 53 tokens, round-trip ✅
- ids: `[2481, 10635, 41, 14719, 402, 4663, 40, 6, 24947, 6, 3539, 41, 10635, 41, 311, 38638, 43, 23852, 314, 43709, 705, 782, 78, 360, 2724, 6413, 4252, 299, 1134, 1228, 6184, 109, 84, 6, 403, 73, 288, 19173, 6, 497] ...`
- tokens: `['21', 'ĠNE', 'J', 'ĠSA', 'ĠG', 'IR', 'I', "'", 'ĠNI', "'", 'IA', 'J', 'ĠNE', 'J', 'ĠS', 'Ãį', 'L', 'IJ', 'ĠI', 'ĠHua', "Ġ'", 'ng', 'o', 'ĠD', 'uk', 'ua', 'Ġsun', 'Ġn', 'ik', 'aj', 'ĠÃ', '±', 'u', "'", 'un', 'j', 'Ġd', 'aran', "'", 'Ġne'] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 49 tokens, round-trip ✅
- ids: `[1691, 8014, 41, 16998, 86109, 40, 6, 42601, 6, 5987, 41, 8014, 41, 328, 53320, 19046, 41, 358, 473, 4381, 364, 71690, 423, 3178, 4381, 7160, 76202, 1662, 1717, 109, 84, 22827, 73, 15627, 276, 6, 841, 73, 379, 7282] ...`
- tokens: `['21', ' NE', 'J', ' SA', ' GIR', 'I', "'", ' NI', "'", 'IA', 'J', ' NE', 'J', ' S', 'Í', 'LI', 'J', ' I', ' H', 'ua', " '", 'ngo', ' D', 'uk', 'ua', ' sun', ' nik', 'aj', ' �', '�', 'u', "'un", 'j', ' dar', 'an', "'", ' ne', 'j', ' y', 'uman'] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

**GPT-4o / GPT-5.x (o200k_base)** — 44 tokens, round-trip ✅
- ids: `[2040, 10920, 41, 19609, 499, 108444, 6, 48630, 6, 7068, 41, 10920, 41, 336, 8463, 14313, 41, 357, 117157, 461, 99829, 121011, 2425, 7334, 34797, 1255, 47973, 84, 9788, 73, 52573, 6, 35681, 342, 9276, 6, 873, 84946, 343, 1866] ...`
- tokens: `['21', ' NE', 'J', ' SA', ' G', 'IRI', "'", ' NI', "'", 'IA', 'J', ' NE', 'J', ' S', 'Í', 'LI', 'J', ' I', ' Hua', " '", 'ngo', ' Duk', 'ua', ' sun', ' nik', 'aj', ' ñ', 'u', "'un", 'j', ' daran', "'", ' nej', ' y', 'uman', "'", ' man', ' yum', 'ig', 'ui'] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

**Gemma 4** — 44 tokens, round-trip ✅
- ids: `[236778, 236770, 8874, 236863, 15850, 667, 107648, 236789, 32426, 236789, 5299, 236863, 8874, 236863, 555, 238999, 22547, 236863, 564, 40749, 756, 162391, 74230, 3271, 3768, 35603, 1196, 131079, 236756, 236789, 18655, 78447, 236789, 40025, 570, 6688, 236789, 880, 69370, 124498] ...`
- tokens: `['2', '1', '▁NE', 'J', '▁SA', '▁G', 'IRI', "'", '▁NI', "'", 'IA', 'J', '▁NE', 'J', '▁S', 'Í', 'LI', 'J', '▁I', '▁Hua', "▁'", 'ngo', '▁Duk', 'ua', '▁sun', '▁nik', 'aj', '▁ñ', 'u', "'", 'unj', '▁daran', "'", '▁nej', '▁y', 'uman', "'", '▁man', '▁yum', 'igui'] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

**Meta Muse Glimmer** — 44 tokens, round-trip ✅
- ids: `[1699, 13702, 54, 20022, 477, 131294, 19, 74186, 19, 5864, 54, 13702, 54, 333, 16302, 14833, 54, 372, 128173, 481, 108814, 110641, 2563, 9943, 47142, 993, 131440, 97, 10722, 86, 56501, 19, 28955, 386, 9321, 19, 976, 69264, 346, 1544] ...`
- tokens: `['21', 'ĠNE', 'J', 'ĠSA', 'ĠG', 'IRI', "'", 'ĠNI', "'", 'IA', 'J', 'ĠNE', 'J', 'ĠS', 'Ãį', 'LI', 'J', 'ĠI', 'ĠHua', "Ġ'", 'ngo', 'ĠDuk', 'ua', 'Ġsun', 'Ġnik', 'aj', 'ĠÃ±', 'u', "'un", 'j', 'Ġdaran', "'", 'Ġnej', 'Ġy', 'uman', "'", 'Ġman', 'Ġyum', 'ig', 'ui'] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

**Mistral Large 3** — 45 tokens, round-trip ❌
- ids: `[1050, 1049, 29156, 32452, 6970, 1073, 8707, 1039, 42859, 1039, 20501, 1074, 29156, 32452, 1205, 34732, 1074, 1073, 1072, 4037, 1039, 1716, 1111, 1068, 2699, 26793, 7624, 1552, 2146, 1241, 1117, 4783, 64023, 12845, 1039, 11214, 1121, 9176, 4525, 2653] ...`
- tokens: `['2', '1', 'NE', 'JS', 'AG', 'I', 'RI', "'", 'NI', "'", 'IA', 'J', 'NE', 'JS', 'Í', 'LI', 'J', 'I', 'H', 'ua', "'", 'ng', 'o', 'D', 'uk', 'uas', 'unn', 'ik', 'aj', 'ñ', 'u', "'un", 'jd', 'aran', "'", 'nej', 'y', 'uman', "'m", 'any'] ...`
- decoded: `21NEJSAGIRI'NI'IAJNEJSÍLIJIHua'ngoDukuasunnikajñu'unjdaran'nejyuman'manyumiguii,n`

**Qwen3.8** — 46 tokens, round-trip ✅
- ids: `[17, 16, 7608, 41, 16101, 82076, 40, 6, 40127, 6, 5681, 41, 7608, 41, 326, 50467, 17982, 41, 353, 175840, 359, 68202, 214607, 4144, 6797, 72545, 1573, 1624, 109, 84, 21372, 73, 177616, 6, 155312, 374, 6913, 6, 855, 66539] ...`
- tokens: `['2', '1', 'ĠNE', 'J', 'ĠSA', 'ĠGIR', 'I', "'", 'ĠNI', "'", 'IA', 'J', 'ĠNE', 'J', 'ĠS', 'Ãį', 'LI', 'J', 'ĠI', 'ĠHua', "Ġ'", 'ngo', 'ĠDuk', 'ua', 'Ġsun', 'Ġnik', 'aj', 'ĠÃ', '±', 'u', "'un", 'j', 'Ġdaran', "'", 'Ġnej', 'Ġy', 'uman', "'", 'Ġman', 'Ġyum'] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

**DeepSeek-V4-Flash** — 46 tokens, round-trip ✅
- ids: `[1602, 19539, 44, 17478, 489, 6290, 43, 9, 67726, 9, 8305, 44, 19539, 44, 327, 34004, 34833, 44, 342, 65846, 905, 127739, 420, 2104, 5207, 6029, 76013, 1587, 110007, 87, 20127, 76, 120254, 9, 35355, 383, 6288, 9, 836, 383] ...`
- tokens: `['21', 'ĠNE', 'J', 'ĠSA', 'ĠG', 'IR', 'I', "'", 'ĠNI', "'", 'IA', 'J', 'ĠNE', 'J', 'ĠS', 'Ãį', 'LI', 'J', 'ĠI', 'ĠHua', "Ġ'", 'ngo', 'ĠD', 'uk', 'ua', 'Ġsun', 'Ġnik', 'aj', 'ĠÃ±', 'u', "'un", 'j', 'Ġdaran', "'", 'Ġnej', 'Ġy', 'uman', "'", 'Ġman', 'Ġy'] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

**GLM-5.2** — 47 tokens, round-trip ✅
- ids: `[99146, 7856, 41, 16573, 84312, 40, 6, 41266, 6, 5863, 41, 7856, 41, 328, 51877, 18506, 41, 358, 472, 4284, 364, 70061, 422, 3101, 4284, 7015, 74511, 1630, 1683, 109, 84, 21997, 73, 136552, 6, 130135, 379, 7136, 6, 883] ...`
- tokens: `['21', 'ĠNE', 'J', 'ĠSA', 'ĠGIR', 'I', "'", 'ĠNI', "'", 'IA', 'J', 'ĠNE', 'J', 'ĠS', 'Ãį', 'LI', 'J', 'ĠI', 'ĠH', 'ua', "Ġ'", 'ngo', 'ĠD', 'uk', 'ua', 'Ġsun', 'Ġnik', 'aj', 'ĠÃ', '±', 'u', "'un", 'j', 'Ġdaran', "'", 'Ġnej', 'Ġy', 'uman', "'", 'Ġman'] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

**Kimi K2.6** — 51 tokens, round-trip ✅
- ids: `[2714, 14504, 41, 28335, 603, 3708, 40, 6, 90123, 6, 10186, 41, 14504, 41, 368, 123744, 31650, 41, 374, 602, 6972, 542, 99821, 522, 4756, 6972, 7870, 326, 2046, 2835, 3648, 109, 84, 46723, 73, 304, 26045, 6, 891, 73] ...`
- tokens: `['21', 'ĠNE', 'J', 'ĠSA', 'ĠG', 'IR', 'I', "'", 'ĠNI', "'", 'IA', 'J', 'ĠNE', 'J', 'ĠS', 'Ãį', 'LI', 'J', 'ĠI', 'ĠH', 'ua', "Ġ'", 'ngo', 'ĠD', 'uk', 'ua', 'Ġsun', 'Ġn', 'ik', 'aj', 'ĠÃ', '±', 'u', "'un", 'j', 'Ġd', 'aran', "'", 'Ġne', 'j'] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

**NLLB-200** — 43 tokens, round-trip ❌
- ids: `[2366, 46988, 248194, 26262, 212, 19477, 248101, 248116, 81216, 248116, 11351, 248194, 46988, 248194, 83, 249957, 61719, 248194, 117, 48720, 238, 64768, 25944, 253, 4491, 50121, 248086, 18818, 248116, 25177, 57703, 248116, 20825, 35, 2439, 248116, 492, 56492, 199, 132387] ...`
- tokens: `['▁21', '▁NE', 'J', '▁SA', '▁G', 'IR', 'I', "'", '▁NI', "'", 'IA', 'J', '▁NE', 'J', '▁S', 'Í', 'LI', 'J', '▁I', '▁Hua', "▁'", 'ngo', '▁Duk', 'ua', '▁sun', '▁nika', 'j', '▁ñu', "'", 'unj', '▁daran', "'", '▁nej', '▁y', 'uman', "'", '▁man', '▁yum', 'ig', 'uii'] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

**ByT5 (pure byte-level)** — 105 tokens, round-trip ✅
- ids: `[53, 52, 35, 81, 72, 77, 35, 86, 68, 35, 74, 76, 85, 76, 42, 35, 81, 76, 42, 76, 68, 77, 35, 81, 72, 77, 35, 86, 198, 144, 79, 76, 77, 35, 76, 35, 75, 120, 100, 35] ...`
- tokens: `['2', '1', ' ', 'N', 'E', 'J', ' ', 'S', 'A', ' ', 'G', 'I', 'R', 'I', "'", ' ', 'N', 'I', "'", 'I', 'A', 'J', ' ', 'N', 'E', 'J', ' ', 'S', 'Ã', '\x8d', 'L', 'I', 'J', ' ', 'I', ' ', 'H', 'u', 'a', ' '] ...`
- decoded: `21 NEJ SA GIRI' NI'IAJ NEJ SÍLIJ I Hua 'ngo Dukua sun nikaj ñu'unj daran' nej yuman' man yumiguii, n…`

---
### tzh — Bats'il k'op

**Source text (first 100 chars):**
> Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …

**Tachiwin (ours)** — 29 tokens, round-trip ✅
- ids: `[3985, 27989, 562, 4100, 668, 3317, 3039, 7194, 560, 761, 598, 4528, 10153, 24816, 48567, 1218, 368, 2340, 38594, 4528, 321, 792, 12648, 30017, 1049, 3925, 1154, 542, 1506]`
- tokens: `['TeĠ', 'machâĢĻ', 'at', 'ikĠ', 'ay', 'ikĠt', 'aĠS', 'ecret', 'ar', 'yo', 'il', 'ĠyuâĢĻunĠ', 'EstadoĠ', 'sok', 'Ġyantik', 'Ġni', 'w', 'akĠ', 'aâĢĻtel', 'ĠyuâĢĻunĠ', 'H', 'aci', 'endaĠ', 'makĠ', 'ayĠ', 'yan', 'tik', ',Ġ', 'âĢ¦']`
- decoded: `Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …`

**GPT-2** — 46 tokens, round-trip ✅
- ids: `[6767, 3235, 447, 247, 265, 1134, 38762, 1134, 20486, 4986, 9437, 331, 84, 447, 247, 403, 10062, 4533, 264, 482, 331, 415, 1134, 299, 14246, 461, 257, 447, 247, 37524, 331, 84, 447, 247, 403, 367, 32009, 7438, 285, 461] ...`
- tokens: `['Te', 'Ġmach', 'âĢ', 'Ļ', 'at', 'ik', 'Ġay', 'ik', 'Ġta', 'ĠSecretary', 'oil', 'Ġy', 'u', 'âĢ', 'Ļ', 'un', 'ĠEst', 'ado', 'Ġs', 'ok', 'Ġy', 'ant', 'ik', 'Ġn', 'iw', 'ak', 'Ġa', 'âĢ', 'Ļ', 'tel', 'Ġy', 'u', 'âĢ', 'Ļ', 'un', 'ĠH', 'aci', 'enda', 'Ġm', 'ak'] ...`
- decoded: `Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 37 tokens, round-trip ✅
- ids: `[6777, 8002, 529, 266, 1609, 19432, 1609, 9637, 12667, 74913, 379, 84, 29719, 41274, 84826, 379, 519, 1609, 13080, 86, 587, 264, 1431, 301, 379, 84, 29719, 473, 25471, 9895, 52016, 19432, 379, 519, 1609, 11, 4696]`
- tokens: `['Te', ' mach', '’', 'at', 'ik', ' ay', 'ik', ' ta', ' Secretary', 'oil', ' y', 'u', '’un', ' Estado', ' sok', ' y', 'ant', 'ik', ' ni', 'w', 'ak', ' a', '’t', 'el', ' y', 'u', '’un', ' H', 'aci', 'enda', ' mak', ' ay', ' y', 'ant', 'ik', ',', ' …']`
- decoded: `Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …`

**GPT-4o / GPT-5.x (o200k_base)** — 29 tokens, round-trip ✅
- ids: `[6352, 4056, 438, 28368, 4199, 507, 2868, 27315, 95134, 27895, 9073, 18936, 31709, 342, 182645, 2565, 52925, 261, 1573, 296, 27895, 9073, 141731, 1902, 4199, 342, 182645, 11, 3762]`
- tokens: `['Te', ' mach', '’', 'atik', ' ay', 'ik', ' ta', ' Secretary', 'oil', ' yu', '’un', ' Estado', ' sok', ' y', 'antik', ' ni', 'wak', ' a', '’t', 'el', ' yu', '’un', ' Hacienda', ' mak', ' ay', ' y', 'antik', ',', ' …']`
- decoded: `Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …`

**Gemma 4** — 31 tokens, round-trip ✅
- ids: `[5548, 3795, 236858, 42998, 6952, 727, 5787, 10289, 30080, 49605, 236858, 602, 31250, 45836, 570, 127801, 4962, 74868, 496, 236858, 32849, 49605, 236858, 602, 163579, 17216, 6952, 570, 127801, 236764, 7881]`
- tokens: `['Te', '▁mach', '’', 'atik', '▁ay', 'ik', '▁ta', '▁Secretary', 'oil', '▁yu', '’', 'un', '▁Estado', '▁sok', '▁y', 'antik', '▁ni', 'wak', '▁a', '’', 'tel', '▁yu', '’', 'un', '▁Hacienda', '▁mak', '▁ay', '▁y', 'antik', ',', '▁…']`
- decoded: `Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …`

**Meta Muse Glimmer** — 29 tokens, round-trip ✅
- ids: `[6429, 5265, 524, 54101, 5593, 558, 4832, 39309, 66973, 52325, 9385, 15222, 33995, 386, 103498, 5737, 57933, 262, 2705, 301, 52325, 9385, 114978, 2782, 5593, 386, 103498, 24, 4410]`
- tokens: `['Te', 'Ġmach', 'âĢĻ', 'atik', 'Ġay', 'ik', 'Ġta', 'ĠSecretary', 'oil', 'Ġyu', 'âĢĻun', 'ĠEstado', 'Ġsok', 'Ġy', 'antik', 'Ġni', 'wak', 'Ġa', 'âĢĻt', 'el', 'Ġyu', 'âĢĻun', 'ĠHacienda', 'Ġmak', 'Ġay', 'Ġy', 'antik', ',', 'ĠâĢ¦']`
- decoded: `Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …`

**Mistral Large 3** — 31 tokens, round-trip ❌
- ids: `[1084, 1356, 1664, 13829, 1417, 1552, 2083, 37055, 1760, 1111, 4110, 1117, 1384, 14572, 3139, 122164, 109545, 2729, 56885, 4004, 1117, 1384, 1072, 16295, 1474, 1325, 1489, 1417, 1121, 109545, 1044]`
- tokens: `['T', 'em', 'ach', 'atik', 'ay', 'ik', 'ta', 'Secret', 'ary', 'o', 'ily', 'u', 'un', 'Est', 'ados', 'oky', 'antik', 'ni', 'wak', 'ately', 'u', 'un', 'H', 'aci', 'end', 'am', 'ak', 'ay', 'y', 'antik', ',']`
- decoded: `TemachatikayiktaSecretaryoilyuunEstadosokyantikniwakatelyuunHaciendamakayyantik,`

**Qwen3.8** — 31 tokens, round-trip ✅
- ids: `[6430, 7597, 515, 179909, 18328, 1524, 9171, 12031, 71305, 374, 84, 27684, 38842, 80839, 374, 227564, 12421, 152738, 264, 1357, 300, 374, 84, 27684, 211729, 49204, 18328, 374, 227564, 11, 4444]`
- tokens: `['Te', 'Ġmach', 'âĢĻ', 'atik', 'Ġay', 'ik', 'Ġta', 'ĠSecretary', 'oil', 'Ġy', 'u', 'âĢĻun', 'ĠEstado', 'Ġsok', 'Ġy', 'antik', 'Ġni', 'wak', 'Ġa', 'âĢĻt', 'el', 'Ġy', 'u', 'âĢĻun', 'ĠHacienda', 'Ġmak', 'Ġay', 'Ġy', 'antik', ',', 'ĠâĢ¦']`
- decoded: `Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …`

**DeepSeek-V4-Flash** — 35 tokens, round-trip ✅
- ids: `[9123, 5526, 442, 40667, 20233, 635, 7875, 16738, 72964, 103592, 442, 371, 34292, 113772, 383, 479, 635, 6157, 115810, 260, 442, 50974, 103592, 442, 371, 437, 18566, 12764, 39269, 20233, 383, 479, 635, 14, 5532]`
- tokens: `['Te', 'Ġmach', 'âĢĻ', 'atik', 'Ġay', 'ik', 'Ġta', 'ĠSecretary', 'oil', 'Ġyu', 'âĢĻ', 'un', 'ĠEstado', 'Ġsok', 'Ġy', 'ant', 'ik', 'Ġni', 'wak', 'Ġa', 'âĢĻ', 'tel', 'Ġyu', 'âĢĻ', 'un', 'ĠH', 'aci', 'enda', 'Ġmak', 'Ġay', 'Ġy', 'ant', 'ik', ',', 'ĠâĢ¦']`
- decoded: `Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …`

**GLM-5.2** — 37 tokens, round-trip ✅
- ids: `[6639, 7845, 527, 266, 1579, 18864, 1579, 9446, 12380, 73239, 379, 84, 28518, 39953, 83036, 379, 517, 1579, 12782, 86, 585, 264, 1405, 301, 379, 84, 28518, 472, 24390, 9692, 50583, 18864, 379, 517, 1579, 11, 4593]`
- tokens: `['Te', 'Ġmach', 'âĢĻ', 'at', 'ik', 'Ġay', 'ik', 'Ġta', 'ĠSecretary', 'oil', 'Ġy', 'u', 'âĢĻun', 'ĠEstado', 'Ġsok', 'Ġy', 'ant', 'ik', 'Ġni', 'w', 'ak', 'Ġa', 'âĢĻt', 'el', 'Ġy', 'u', 'âĢĻun', 'ĠH', 'aci', 'enda', 'Ġmak', 'Ġay', 'Ġy', 'ant', 'ik', ',', 'ĠâĢ¦']`
- decoded: `Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …`

**Kimi K2.6** — 37 tokens, round-trip ✅
- ids: `[11273, 12506, 553, 94383, 38524, 2046, 17653, 24034, 53606, 364, 84, 159510, 132794, 278, 687, 364, 632, 2046, 13126, 86, 732, 261, 1639, 323, 364, 84, 159510, 602, 48649, 20120, 53581, 38524, 364, 632, 2046, 11, 13673]`
- tokens: `['Te', 'Ġmach', 'âĢĻ', 'atik', 'Ġay', 'ik', 'Ġta', 'ĠSecretary', 'oil', 'Ġy', 'u', 'âĢĻun', 'ĠEstado', 'Ġs', 'ok', 'Ġy', 'ant', 'ik', 'Ġni', 'w', 'ak', 'Ġa', 'âĢĻt', 'el', 'Ġy', 'u', 'âĢĻun', 'ĠH', 'aci', 'enda', 'Ġmak', 'Ġay', 'Ġy', 'ant', 'ik', ',', 'ĠâĢ¦']`
- decoded: `Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …`

**NLLB-200** — 33 tokens, round-trip ❌
- ids: `[2048, 11705, 3, 9231, 153798, 133, 59799, 74348, 73, 2751, 3, 24, 31324, 7024, 4068, 1188, 158, 3301, 9, 3, 11045, 2751, 3, 24, 1644, 149, 1171, 732, 761, 4068, 1188, 248079, 622]`
- tokens: `['▁Te', '▁mach', '<unk>', 'atik', '▁ayik', '▁ta', '▁Secret', 'aryo', 'il', '▁yu', '<unk>', 'un', '▁Estado', '▁sok', '▁yan', 'tik', '▁ni', 'wak', '▁a', '<unk>', 'tel', '▁yu', '<unk>', 'un', '▁Ha', 'ci', 'enda', '▁mak', '▁ay', '▁yan', 'tik', ',', '▁...']`
- decoded: `Te mach<unk>atik ayik ta Secretaryoil yu<unk>un Estado sok yantik niwak a<unk>tel yu<unk>un Hacienda…`

**ByT5 (pure byte-level)** — 111 tokens, round-trip ✅
- ids: `[87, 104, 35, 112, 100, 102, 107, 229, 131, 156, 100, 119, 108, 110, 35, 100, 124, 108, 110, 35, 119, 100, 35, 86, 104, 102, 117, 104, 119, 100, 117, 124, 114, 108, 111, 35, 124, 120, 229, 131] ...`
- tokens: `['T', 'e', ' ', 'm', 'a', 'c', 'h', 'â', '\x80', '\x99', 'a', 't', 'i', 'k', ' ', 'a', 'y', 'i', 'k', ' ', 't', 'a', ' ', 'S', 'e', 'c', 'r', 'e', 't', 'a', 'r', 'y', 'o', 'i', 'l', ' ', 'y', 'u', 'â', '\x80'] ...`
- decoded: `Te mach’atik ayik ta Secretaryoil yu’un Estado sok yantik niwak a’tel yu’un Hacienda mak ay yantik, …`

---
### tzo — Bats'i k'op

**Source text (first 100 chars):**
> Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…

**Tachiwin (ours)** — 24 tokens, round-trip ✅
- ids: `[333, 1131, 20253, 1273, 2340, 15210, 4528, 51468, 22507, 55691, 636, 35805, 53163, 1358, 1210, 12475, 4797, 21993, 8132, 4672, 4902, 580, 1693, 1506]`
- tokens: `['T', 'iĠs', 'nail', 'alt', 'akĠ', 'abtel', 'ĠyuâĢĻunĠ', 'JtunelĠjvuâĢĻ', 'elĠtaĠs', 'junlej', 'Ġy', 'osilalĠMejik', 'oeĠ', 'oyĠ', 'meĠ', 'yajt', 'ukâĢĻ', 'ulan', 'van', 'ejĠt', 'aĠyu', 'ti', 'lal', 'âĢ¦']`
- decoded: `Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…`

**GPT-2** — 50 tokens, round-trip ✅
- ids: `[40533, 47374, 2501, 461, 450, 37524, 331, 84, 447, 247, 403, 449, 28286, 417, 474, 40939, 447, 247, 417, 20486, 264, 29741, 293, 73, 331, 418, 346, 282, 2185, 73, 1134, 2577, 35104, 502, 331, 1228, 83, 2724, 447, 247] ...`
- tokens: `['Ti', 'Ġsnail', 'alt', 'ak', 'Ġab', 'tel', 'Ġy', 'u', 'âĢ', 'Ļ', 'un', 'ĠJ', 'tun', 'el', 'Ġj', 'vu', 'âĢ', 'Ļ', 'el', 'Ġta', 'Ġs', 'jun', 'le', 'j', 'Ġy', 'os', 'il', 'al', 'ĠMe', 'j', 'ik', 'oe', 'Ġoy', 'Ġme', 'Ġy', 'aj', 't', 'uk', 'âĢ', 'Ļ'] ...`
- decoded: `Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 46 tokens, round-trip ✅
- ids: `[46451, 4224, 607, 3223, 587, 671, 23774, 379, 84, 29719, 622, 83, 359, 301, 503, 46790, 529, 301, 9637, 38536, 359, 273, 73, 379, 437, 321, 278, 87245, 1609, 4748, 70448, 757, 379, 1662, 83, 3178, 529, 51835, 85, 2194] ...`
- tokens: `['Ti', ' sn', 'ail', 'alt', 'ak', ' ab', 'tel', ' y', 'u', '’un', ' J', 't', 'un', 'el', ' j', 'vu', '’', 'el', ' ta', ' sj', 'un', 'le', 'j', ' y', 'os', 'il', 'al', ' Mej', 'ik', 'oe', ' oy', ' me', ' y', 'aj', 't', 'uk', '’', 'ulan', 'v', 'ane'] ...`
- decoded: `Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…`

**GPT-4o / GPT-5.x (o200k_base)** — 38 tokens, round-trip ✅
- ids: `[39091, 171062, 3271, 422, 692, 36445, 27895, 9073, 643, 162798, 296, 441, 18925, 190669, 2868, 14870, 373, 130425, 160694, 311, 280, 119679, 507, 5578, 26603, 668, 342, 104385, 1160, 438, 28204, 85, 105605, 2868, 342, 2056, 280, 1131]`
- tokens: `['Ti', ' snail', 'alt', 'ak', ' ab', 'tel', ' yu', '’un', ' J', 'tun', 'el', ' j', 'vu', '’el', ' ta', ' sj', 'un', 'lej', ' yos', 'il', 'al', ' Mej', 'ik', 'oe', ' oy', ' me', ' y', 'ajt', 'uk', '’', 'ulan', 'v', 'anej', ' ta', ' y', 'util', 'al', '…']`
- decoded: `Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[30284, 74191, 3404, 628, 763, 32849, 49605, 236858, 602, 730, 138718, 535, 673, 25156, 236858, 535, 5787, 33480, 602, 90219, 570, 103649, 514, 3060, 123569, 4755, 52316, 786, 570, 1196, 145013, 236858, 28361, 236766, 99083, 5787, 570, 2349, 514, 237064]`
- tokens: `['Ti', '▁snail', 'alt', 'ak', '▁ab', 'tel', '▁yu', '’', 'un', '▁J', 'tun', 'el', '▁j', 'vu', '’', 'el', '▁ta', '▁sj', 'un', 'lej', '▁y', 'osil', 'al', '▁Me', 'jik', 'oe', '▁oy', '▁me', '▁y', 'aj', 'tuk', '’', 'ulan', 'v', 'anej', '▁ta', '▁y', 'util', 'al', '…']`
- decoded: `Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[41631, 197465, 2933, 447, 799, 33694, 52325, 9385, 605, 166308, 301, 493, 25592, 524, 301, 4832, 30522, 309, 56604, 386, 342, 320, 278, 134448, 558, 7251, 30731, 768, 386, 993, 28046, 524, 19750, 98, 40249, 4832, 386, 1654, 278, 1456]`
- tokens: `['Ti', 'Ġsnail', 'alt', 'ak', 'Ġab', 'tel', 'Ġyu', 'âĢĻun', 'ĠJ', 'tun', 'el', 'Ġj', 'vu', 'âĢĻ', 'el', 'Ġta', 'Ġsj', 'un', 'lej', 'Ġy', 'os', 'il', 'al', 'ĠMej', 'ik', 'oe', 'Ġoy', 'Ġme', 'Ġy', 'aj', 'tuk', 'âĢĻ', 'ulan', 'v', 'anej', 'Ġta', 'Ġy', 'util', 'al', 'âĢ¦']`
- decoded: `Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…`

**Mistral Large 3** — 37 tokens, round-trip ❌
- ids: `[1084, 1275, 1110, 1986, 3464, 1489, 78433, 1944, 1117, 1384, 1074, 1116, 1384, 48738, 22786, 81818, 71271, 36811, 48796, 1318, 1279, 9180, 1106, 8003, 1101, 2340, 1804, 1121, 74165, 2699, 30472, 1118, 2868, 26082, 1417, 5094, 1279]`
- tokens: `['T', 'is', 'n', 'ail', 'alt', 'ak', 'abt', 'ely', 'u', 'un', 'J', 't', 'un', 'elj', 'vu', 'eltas', 'jun', 'lej', 'yos', 'il', 'al', 'Me', 'j', 'iko', 'e', 'oy', 'me', 'y', 'ajt', 'uk', 'ulan', 'v', 'ane', 'jt', 'ay', 'util', 'al']`
- decoded: `TisnailaltakabtelyuunJtuneljvueltasjunlejyosilalMejikoeoymeyajtukulanvanejtayutilal`

**Qwen3.8** — 43 tokens, round-trip ✅
- ids: `[43838, 3995, 589, 3045, 570, 650, 22211, 374, 84, 27684, 604, 83, 354, 300, 492, 44169, 515, 300, 9171, 36198, 354, 194167, 374, 428, 319, 278, 83171, 1524, 4493, 67002, 728, 374, 1573, 159024, 515, 49028, 85, 224553, 9171, 374] ...`
- tokens: `['Ti', 'Ġsn', 'ail', 'alt', 'ak', 'Ġab', 'tel', 'Ġy', 'u', 'âĢĻun', 'ĠJ', 't', 'un', 'el', 'Ġj', 'vu', 'âĢĻ', 'el', 'Ġta', 'Ġsj', 'un', 'lej', 'Ġy', 'os', 'il', 'al', 'ĠMej', 'ik', 'oe', 'Ġoy', 'Ġme', 'Ġy', 'aj', 'tuk', 'âĢĻ', 'ulan', 'v', 'anej', 'Ġta', 'Ġy'] ...`
- decoded: `Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…`

**DeepSeek-V4-Flash** — 45 tokens, round-trip ✅
- ids: `[38556, 98157, 4696, 480, 639, 50974, 103592, 442, 371, 552, 86, 371, 317, 597, 33026, 442, 317, 7875, 49214, 371, 302, 76, 383, 117823, 282, 3428, 76, 635, 5670, 277, 91, 678, 383, 1587, 86, 2104, 442, 29541, 88, 95510] ...`
- tokens: `['Ti', 'Ġsnail', 'alt', 'ak', 'Ġab', 'tel', 'Ġyu', 'âĢĻ', 'un', 'ĠJ', 't', 'un', 'el', 'Ġj', 'vu', 'âĢĻ', 'el', 'Ġta', 'Ġsj', 'un', 'le', 'j', 'Ġy', 'osil', 'al', 'ĠMe', 'j', 'ik', 'oe', 'Ġo', 'y', 'Ġme', 'Ġy', 'aj', 't', 'uk', 'âĢĻ', 'ulan', 'v', 'anej'] ...`
- decoded: `Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…`

**GLM-5.2** — 43 tokens, round-trip ✅
- ids: `[45083, 4131, 604, 3145, 585, 668, 22863, 379, 84, 28518, 619, 83, 359, 301, 502, 45420, 527, 301, 9446, 37242, 359, 129759, 379, 436, 321, 278, 85433, 1579, 4644, 68837, 752, 379, 1630, 143264, 527, 50402, 85, 139103, 9446, 379] ...`
- tokens: `['Ti', 'Ġsn', 'ail', 'alt', 'ak', 'Ġab', 'tel', 'Ġy', 'u', 'âĢĻun', 'ĠJ', 't', 'un', 'el', 'Ġj', 'vu', 'âĢĻ', 'el', 'Ġta', 'Ġsj', 'un', 'lej', 'Ġy', 'os', 'il', 'al', 'ĠMej', 'ik', 'oe', 'Ġoy', 'Ġme', 'Ġy', 'aj', 'tuk', 'âĢĻ', 'ulan', 'v', 'anej', 'Ġta', 'Ġy'] ...`
- decoded: `Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…`

**Kimi K2.6** — 46 tokens, round-trip ✅
- ids: `[72366, 157701, 5089, 732, 828, 56095, 364, 84, 159510, 901, 83, 445, 323, 712, 57950, 553, 323, 17653, 278, 81738, 281, 73, 364, 580, 334, 283, 6318, 73, 2046, 5353, 122633, 1019, 364, 2835, 83, 4756, 553, 39500, 85, 3630] ...`
- tokens: `['Ti', 'Ġsnail', 'alt', 'ak', 'Ġab', 'tel', 'Ġy', 'u', 'âĢĻun', 'ĠJ', 't', 'un', 'el', 'Ġj', 'vu', 'âĢĻ', 'el', 'Ġta', 'Ġs', 'jun', 'le', 'j', 'Ġy', 'os', 'il', 'al', 'ĠMe', 'j', 'ik', 'oe', 'Ġoy', 'Ġme', 'Ġy', 'aj', 't', 'uk', 'âĢĻ', 'ulan', 'v', 'ane'] ...`
- decoded: `Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…`

**NLLB-200** — 40 tokens, round-trip ❌
- ids: `[2230, 18246, 150880, 8619, 513, 11045, 2751, 3, 24, 156, 72838, 60, 61, 988, 3, 60, 133, 5849, 24, 15572, 44231, 150880, 1680, 248086, 904, 248061, 9322, 239, 160, 248086, 1073, 3, 9159, 248082, 64253, 133, 35, 2047, 5977, 284]`
- tokens: `['▁Ti', '▁sna', 'ilal', 'tak', '▁ab', 'tel', '▁yu', '<unk>', 'un', '▁J', 'tun', 'el', '▁j', 'vu', '<unk>', 'el', '▁ta', '▁sj', 'un', 'lej', '▁yos', 'ilal', '▁Me', 'j', 'iko', 'e', '▁oy', '▁me', '▁ya', 'j', 'tuk', '<unk>', 'ulan', 'v', 'anej', '▁ta', '▁y', 'uti', 'lal', '...']`
- decoded: `Ti snailaltak abtel yu<unk>un Jtunel jvu<unk>el ta sjunlej yosilal Mejikoe oy me yajtuk<unk>ulanvane…`

**ByT5 (pure byte-level)** — 109 tokens, round-trip ✅
- ids: `[87, 108, 35, 118, 113, 100, 108, 111, 100, 111, 119, 100, 110, 35, 100, 101, 119, 104, 111, 35, 124, 120, 229, 131, 156, 120, 113, 35, 77, 119, 120, 113, 104, 111, 35, 109, 121, 120, 229, 131] ...`
- tokens: `['T', 'i', ' ', 's', 'n', 'a', 'i', 'l', 'a', 'l', 't', 'a', 'k', ' ', 'a', 'b', 't', 'e', 'l', ' ', 'y', 'u', 'â', '\x80', '\x99', 'u', 'n', ' ', 'J', 't', 'u', 'n', 'e', 'l', ' ', 'j', 'v', 'u', 'â', '\x80'] ...`
- decoded: `Ti snailaltak abtel yu’un Jtunel jvu’el ta sjunlej yosilal Mejikoe oy me yajtuk’ulanvanej ta yutilal…`

---
### yaq — Yo'em noki

**Source text (first 100 chars):**
> b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…

**Tachiwin (ours)** — 31 tokens, round-trip ✅
- ids: `[14085, 323, 14967, 4990, 2392, 28366, 7865, 8247, 8219, 596, 3367, 1434, 6982, 910, 29770, 4065, 892, 716, 624, 3295, 7206, 18175, 10789, 876, 14596, 53941, 1364, 8579, 593, 707, 1506]`
- tokens: `['b)Ġ', 'J', 'uĠli', 'sen', 'yoĠ', 'intoĠj', 'umeĠ', 'poli', 'itik', 'am', 'Ġna', 'uĠch', 'aâĢĻan', 'eâĢĻ', 'epoĠ', 'aman', 'iĠj', 'um', 'Ġp', 'ijk', 'alis', 'asion', 'poĠ', 'lu', 'ulaĠ', 'intoĠk', 'ont', 'rolĠ', 're', 'ku', 'âĢ¦']`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…`

**GPT-2** — 43 tokens, round-trip ✅
- ids: `[65, 8, 12585, 300, 13254, 8226, 656, 474, 2454, 755, 72, 270, 1134, 321, 299, 559, 17792, 447, 247, 1531, 447, 247, 538, 78, 716, 3216, 474, 388, 279, 45961, 27315, 4247, 7501, 300, 84, 4712, 656, 479, 756, 3225] ...`
- tokens: `['b', ')', 'ĠJu', 'Ġl', 'isen', 'yo', 'Ġinto', 'Ġj', 'ume', 'Ġpol', 'i', 'it', 'ik', 'am', 'Ġn', 'au', 'Ġcha', 'âĢ', 'Ļ', 'ane', 'âĢ', 'Ļ', 'ep', 'o', 'Ġam', 'ani', 'Ġj', 'um', 'Ġp', 'ijk', 'alis', 'asion', 'po', 'Ġl', 'u', 'ula', 'Ġinto', 'Ġk', 'ont', 'rol'] ...`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 37 tokens, round-trip ✅
- ids: `[65, 8, 22410, 326, 24004, 16417, 1139, 503, 3972, 1499, 72, 275, 1609, 309, 93562, 13826, 529, 2194, 529, 752, 78, 1097, 5676, 503, 372, 281, 19275, 35965, 18239, 5481, 25774, 5724, 1139, 97134, 312, 12407, 1981]`
- tokens: `['b', ')', ' Ju', ' l', 'isen', 'yo', ' into', ' j', 'ume', ' pol', 'i', 'it', 'ik', 'am', ' nau', ' cha', '’', 'ane', '’', 'ep', 'o', ' am', 'ani', ' j', 'um', ' p', 'ijk', 'alis', 'asion', 'po', ' lu', 'ula', ' into', ' kontrol', ' re', 'ku', '…']`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…`

**GPT-4o / GPT-5.x (o200k_base)** — 33 tokens, round-trip ✅
- ids: `[65, 8, 20176, 305, 11186, 4925, 1511, 441, 3095, 57841, 99458, 313, 27183, 7884, 438, 1986, 438, 135024, 939, 3048, 33633, 275, 2852, 12375, 10580, 2519, 8620, 3419, 1511, 48660, 322, 4159, 1131]`
- tokens: `['b', ')', ' Ju', ' l', 'isen', 'yo', ' into', ' j', 'ume', ' poli', 'itik', 'am', ' nau', ' cha', '’', 'ane', '’', 'epo', ' am', 'ani', ' jum', ' p', 'ijk', 'alis', 'asion', 'po', ' lu', 'ula', ' into', ' kontrol', ' re', 'ku', '…']`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…`

**Gemma 4** — 33 tokens, round-trip ✅
- ids: `[236763, 236768, 16527, 537, 13368, 9671, 1131, 673, 2392, 67398, 100664, 546, 43397, 8700, 236858, 1629, 236858, 129717, 1006, 3236, 111105, 510, 12065, 17037, 7572, 2661, 9538, 2903, 1131, 45130, 544, 4581, 237064]`
- tokens: `['b', ')', '▁Ju', '▁l', 'isen', 'yo', '▁into', '▁j', 'ume', '▁poli', 'itik', 'am', '▁nau', '▁cha', '’', 'ane', '’', 'epo', '▁am', 'ani', '▁jum', '▁p', 'ijk', 'alis', 'asion', 'po', '▁lu', 'ula', '▁into', '▁kontrol', '▁re', 'ku', '…']`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…`

**Meta Muse Glimmer** — 33 tokens, round-trip ✅
- ids: `[78, 21, 17096, 311, 11824, 13021, 1629, 493, 2294, 50525, 94137, 316, 33798, 11192, 524, 1820, 136425, 91, 1045, 4086, 74660, 117293, 16912, 280, 30650, 1845, 6708, 2758, 1629, 30050, 348, 3564, 1456]`
- tokens: `['b', ')', 'ĠJu', 'Ġl', 'isen', 'yo', 'Ġinto', 'Ġj', 'ume', 'Ġpoli', 'itik', 'am', 'Ġnau', 'Ġcha', 'âĢĻ', 'ane', 'âĢĻep', 'o', 'Ġam', 'ani', 'Ġjum', 'Ġpij', 'kal', 'is', 'asion', 'po', 'Ġlu', 'ula', 'Ġinto', 'Ġkontrol', 'Ġre', 'ku', 'âĢ¦']`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…`

**Mistral Large 3** — 33 tokens, round-trip ❌
- ids: `[1098, 1041, 36156, 9823, 1121, 3663, 3659, 1403, 2003, 8153, 79503, 1325, 1110, 1786, 4202, 2868, 2003, 1111, 10833, 2043, 4939, 23216, 27858, 9131, 14342, 1117, 1366, 1493, 11754, 1697, 2401, 1273, 4106]`
- tokens: `['b', ')', 'Jul', 'isen', 'y', 'oint', 'oj', 'um', 'ep', 'oli', 'itik', 'am', 'n', 'au', 'cha', 'ane', 'ep', 'o', 'aman', 'ij', 'ump', 'ijk', 'alis', 'asion', 'pol', 'u', 'ul', 'ain', 'tok', 'ont', 'rol', 're', 'ku']`
- decoded: `b)Julisenyointojumepoliitikamnauchaaneepoamanijumpijkalisasionpoluulaintokontrolreku`

**Qwen3.8** — 34 tokens, round-trip ✅
- ids: `[65, 8, 21006, 324, 22408, 15560, 1083, 492, 3754, 177974, 155448, 308, 89270, 13127, 515, 2077, 515, 724, 78, 1044, 5385, 190972, 280, 18187, 33708, 17236, 5200, 23962, 5432, 1083, 92714, 311, 11788, 1873]`
- tokens: `['b', ')', 'ĠJu', 'Ġl', 'isen', 'yo', 'Ġinto', 'Ġj', 'ume', 'Ġpoli', 'itik', 'am', 'Ġnau', 'Ġcha', 'âĢĻ', 'ane', 'âĢĻ', 'ep', 'o', 'Ġam', 'ani', 'Ġjum', 'Ġp', 'ijk', 'alis', 'asion', 'po', 'Ġlu', 'ula', 'Ġinto', 'Ġkontrol', 'Ġre', 'ku', 'âĢ¦']`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…`

**DeepSeek-V4-Flash** — 36 tokens, round-trip ✅
- ids: `[68, 11, 23055, 314, 16682, 14371, 1055, 597, 3041, 98074, 279, 635, 356, 41200, 15782, 442, 2561, 442, 755, 81, 1030, 6498, 597, 395, 280, 10637, 22074, 8775, 4269, 21116, 4171, 1055, 58904, 322, 6648, 1248]`
- tokens: `['b', ')', 'ĠJu', 'Ġl', 'isen', 'yo', 'Ġinto', 'Ġj', 'ume', 'Ġpoli', 'it', 'ik', 'am', 'Ġnau', 'Ġcha', 'âĢĻ', 'ane', 'âĢĻ', 'ep', 'o', 'Ġam', 'ani', 'Ġj', 'um', 'Ġp', 'ijk', 'alis', 'asion', 'po', 'Ġlu', 'ula', 'Ġinto', 'Ġkontrol', 'Ġre', 'ku', 'âĢ¦']`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…`

**GLM-5.2** — 35 tokens, round-trip ✅
- ids: `[65, 8, 21619, 326, 23066, 16019, 1119, 502, 3885, 130826, 132226, 309, 91685, 13508, 527, 2145, 527, 747, 78, 1079, 5559, 502, 372, 281, 18717, 34691, 17740, 5368, 24667, 5607, 1119, 95228, 312, 12127, 1940]`
- tokens: `['b', ')', 'ĠJu', 'Ġl', 'isen', 'yo', 'Ġinto', 'Ġj', 'ume', 'Ġpoli', 'itik', 'am', 'Ġnau', 'Ġcha', 'âĢĻ', 'ane', 'âĢĻ', 'ep', 'o', 'Ġam', 'ani', 'Ġj', 'um', 'Ġp', 'ijk', 'alis', 'asion', 'po', 'Ġlu', 'ula', 'Ġinto', 'Ġkontrol', 'Ġre', 'ku', 'âĢ¦']`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…`

**Kimi K2.6** — 38 tokens, round-trip ✅
- ids: `[65, 8, 36579, 340, 41036, 18009, 1576, 712, 5950, 2491, 72, 277, 2046, 336, 150649, 28833, 553, 3630, 553, 1078, 78, 1491, 12098, 712, 451, 286, 31051, 49444, 31856, 7138, 46112, 8817, 1576, 42564, 2141, 333, 15759, 4635]`
- tokens: `['b', ')', 'ĠJu', 'Ġl', 'isen', 'yo', 'Ġinto', 'Ġj', 'ume', 'Ġpol', 'i', 'it', 'ik', 'am', 'Ġnau', 'Ġcha', 'âĢĻ', 'ane', 'âĢĻ', 'ep', 'o', 'Ġam', 'ani', 'Ġj', 'um', 'Ġp', 'ijk', 'alis', 'asion', 'po', 'Ġlu', 'ula', 'Ġinto', 'Ġkont', 'rol', 'Ġre', 'ku', 'âĢ¦']`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…`

**NLLB-200** — 31 tokens, round-trip ❌
- ids: `[16, 248161, 11213, 4272, 24738, 9174, 61, 2244, 2741, 34684, 34, 8414, 1774, 3, 370, 3, 248061, 449, 98466, 7639, 780, 17656, 3556, 20726, 449, 873, 493, 9174, 10627, 212154, 284]`
- tokens: `['▁b', ')', '▁Ju', '▁lis', 'enyo', '▁into', '▁j', 'ume', '▁poli', 'itik', 'am', '▁nau', '▁cha', '<unk>', 'ane', '<unk>', 'e', 'po', '▁amani', '▁jum', '▁pi', 'jk', 'alis', 'asion', 'po', '▁lu', 'ula', '▁into', '▁kontrol', '▁reku', '...']`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha<unk>ane<unk>epo amani jum pijkalisasionpo luula into kont…`

**ByT5 (pure byte-level)** — 107 tokens, round-trip ✅
- ids: `[101, 44, 35, 77, 120, 35, 111, 108, 118, 104, 113, 124, 114, 35, 108, 113, 119, 114, 35, 109, 120, 112, 104, 35, 115, 114, 111, 108, 108, 119, 108, 110, 100, 112, 35, 113, 100, 120, 35, 102] ...`
- tokens: `['b', ')', ' ', 'J', 'u', ' ', 'l', 'i', 's', 'e', 'n', 'y', 'o', ' ', 'i', 'n', 't', 'o', ' ', 'j', 'u', 'm', 'e', ' ', 'p', 'o', 'l', 'i', 'i', 't', 'i', 'k', 'a', 'm', ' ', 'n', 'a', 'u', ' ', 'c'] ...`
- decoded: `b) Ju lisenyo into jume poliitikam nau cha’ane’epo amani jum pijkalisasionpo luula into kontrol reku…`

---
### zaq — Tisa

**Source text (first 100 chars):**
> que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…

**Tachiwin (ours)** — 33 tokens, round-trip ✅
- ids: `[564, 20214, 4017, 796, 576, 2620, 53449, 9903, 910, 15456, 2507, 1100, 552, 1192, 4287, 4017, 978, 725, 1156, 20351, 29358, 1986, 1892, 715, 9880, 768, 8010, 3724, 583, 1192, 597, 42567, 1506]`
- tokens: `['qu', 'eâĢĻ,Ġ', 'âĢĶÂ¿', 'bi', 'ca', 'aĠdi', 'aga,Ġ', 'xiÃ±', 'eâĢĻ', 'Ġcad', 'iĠgu', 'ini', 'in', 'uâĢĻ', 'ĠneĠ', 'âĢĶÂ¿', 'oy', 'e,Ġ', 'porĠ', 'quÃ©Ġn', 'oĠhab', 'lam', 'osĠyĠ', 'con', 'vivi', '-Ġ', 'guid', 'aag', 'un', 'uâĢĻ', 'Ġj', 'niĠg', 'âĢ¦']`
- decoded: `que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…`

**GPT-2** — 58 tokens, round-trip ✅
- ids: `[4188, 447, 247, 11, 851, 126, 123, 65, 3970, 64, 2566, 8126, 11, 2124, 72, 12654, 68, 447, 247, 269, 9189, 915, 5362, 259, 84, 447, 247, 497, 851, 126, 123, 726, 68, 11, 16964, 627, 2634, 645, 387, 2436] ...`
- tokens: `['que', 'âĢ', 'Ļ', ',', 'ĠâĢĶ', 'Â', '¿', 'b', 'ica', 'a', 'Ġdi', 'aga', ',', 'Ġx', 'i', 'Ã±', 'e', 'âĢ', 'Ļ', 'Ġc', 'adi', 'Ġgu', 'ini', 'in', 'u', 'âĢ', 'Ļ', 'Ġne', 'ĠâĢĶ', 'Â', '¿', 'oy', 'e', ',', 'Ġpor', 'Ġqu', 'Ã©', 'Ġno', 'Ġha', 'bl'] ...`
- decoded: `que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 46 tokens, round-trip ✅
- ids: `[593, 20182, 2001, 31282, 65, 3074, 64, 1891, 12748, 11, 38690, 5771, 68, 529, 272, 2836, 1709, 6729, 258, 84, 529, 841, 2001, 31282, 2303, 68, 11, 4247, 43388, 912, 6183, 75, 10808, 379, 5804, 33920, 12, 1709, 4849, 351] ...`
- tokens: `['que', '’,', ' —', '¿', 'b', 'ica', 'a', ' di', 'aga', ',', ' xi', 'ñ', 'e', '’', ' c', 'adi', ' gu', 'ini', 'in', 'u', '’', ' ne', ' —', '¿', 'oy', 'e', ',', ' por', ' qué', ' no', ' hab', 'l', 'amos', ' y', ' conv', 'ivi', '-', ' gu', 'ida', 'ag'] ...`
- decoded: `que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…`

**GPT-4o / GPT-5.x (o200k_base)** — 40 tokens, round-trip ✅
- ids: `[1126, 16140, 2733, 11986, 65, 1578, 64, 1320, 4611, 11, 26869, 136573, 438, 274, 3040, 1704, 2363, 9712, 438, 453, 2733, 11986, 61103, 11, 1382, 18998, 860, 143324, 342, 6535, 14709, 12, 141588, 348, 18603, 438, 441, 1906, 329, 1131]`
- tokens: `['que', '’,', ' —', '¿', 'b', 'ica', 'a', ' di', 'aga', ',', ' xi', 'ñe', '’', ' c', 'adi', ' gu', 'ini', 'inu', '’', ' ne', ' —', '¿', 'oye', ',', ' por', ' qué', ' no', ' hablamos', ' y', ' conv', 'ivi', '-', ' guida', 'ag', 'unu', '’', ' j', 'ni', ' g', '…']`
- decoded: `que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…`

**Gemma 4** — 38 tokens, round-trip ✅
- ids: `[1249, 13536, 225434, 226570, 236746, 1001, 7409, 236764, 40702, 237168, 236744, 236858, 505, 2175, 1533, 2818, 8928, 236858, 770, 225434, 58186, 236764, 1839, 15300, 951, 141251, 570, 5492, 14930, 236772, 105924, 582, 20877, 236858, 673, 3598, 549, 237064]`
- tokens: `['que', '’,', '▁—¿', 'bica', 'a', '▁di', 'aga', ',', '▁xi', 'ñ', 'e', '’', '▁c', 'adi', '▁gu', 'ini', 'inu', '’', '▁ne', '▁—¿', 'oye', ',', '▁por', '▁qué', '▁no', '▁hablamos', '▁y', '▁conv', 'ivi', '-', '▁guida', 'ag', 'unu', '’', '▁j', 'ni', '▁g', '…']`
- decoded: `que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[1131, 19198, 2290, 10086, 78, 1572, 77, 814, 7425, 24, 39010, 2261, 81, 524, 271, 2129, 2439, 2529, 9285, 524, 498, 2290, 10086, 77338, 24, 1429, 18229, 916, 196118, 386, 8380, 11627, 25, 77819, 362, 15104, 524, 132076, 343, 1456]`
- tokens: `['que', 'âĢĻ,', 'ĠâĢĶ', 'Â¿', 'b', 'ica', 'a', 'Ġdi', 'aga', ',', 'Ġxi', 'Ã±', 'e', 'âĢĻ', 'Ġc', 'adi', 'Ġgu', 'ini', 'inu', 'âĢĻ', 'Ġne', 'ĠâĢĶ', 'Â¿', 'oye', ',', 'Ġpor', 'ĠquÃ©', 'Ġno', 'Ġhablamos', 'Ġy', 'Ġconv', 'ivi', '-', 'Ġguida', 'ag', 'unu', 'âĢĻ', 'Ġjni', 'Ġg', 'âĢ¦']`
- decoded: `que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…`

**Mistral Large 3** — 37 tokens, round-trip ❌
- ids: `[1872, 1044, 1191, 1098, 2459, 3614, 9820, 1044, 15039, 1241, 2025, 1332, 8718, 3598, 1259, 2471, 1191, 2340, 1101, 1044, 2929, 1348, 1233, 1110, 2523, 4219, 8770, 1121, 50082, 19019, 56710, 3050, 1393, 1384, 7657, 1110, 1351]`
- tokens: `['que', ',', '¿', 'b', 'ica', 'adi', 'aga', ',', 'xi', 'ñ', 'ec', 'ad', 'igu', 'ini', 'in', 'une', '¿', 'oy', 'e', ',', 'por', 'qu', 'é', 'n', 'oh', 'abl', 'amos', 'y', 'conv', 'ivi', '-gu', 'ida', 'ag', 'un', 'uj', 'n', 'ig']`
- decoded: `que,¿bicaadiaga,xiñecadiguiniinune¿oye,porquénohablamosyconvivi-guidaagunujnig`

**Qwen3.8** — 42 tokens, round-trip ✅
- ids: `[576, 19009, 1892, 29197, 65, 2906, 64, 1789, 12109, 11, 36346, 5476, 68, 515, 272, 2679, 1616, 6383, 155248, 515, 808, 1892, 29197, 2181, 68, 11, 4018, 40883, 874, 228037, 374, 5508, 31732, 12, 175079, 346, 60156, 515, 492, 7505] ...`
- tokens: `['que', 'âĢĻ,', 'ĠâĢĶ', 'Â¿', 'b', 'ica', 'a', 'Ġdi', 'aga', ',', 'Ġxi', 'Ã±', 'e', 'âĢĻ', 'Ġc', 'adi', 'Ġgu', 'ini', 'inu', 'âĢĻ', 'Ġne', 'ĠâĢĶ', 'Â¿', 'oy', 'e', ',', 'Ġpor', 'ĠquÃ©', 'Ġno', 'Ġhablamos', 'Ġy', 'Ġconv', 'ivi', '-', 'Ġguida', 'ag', 'unu', 'âĢĻ', 'Ġj', 'ni'] ...`
- decoded: `que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[3331, 9826, 2136, 33957, 68, 3309, 67, 1298, 13913, 14, 44357, 5119, 71, 442, 274, 8616, 1899, 4981, 13667, 442, 522, 2136, 33957, 83628, 14, 3689, 38170, 1119, 4917, 7731, 376, 383, 7594, 18463, 15, 1899, 4650, 409, 103246, 442] ...`
- tokens: `['que', 'âĢĻ,', 'ĠâĢĶ', 'Â¿', 'b', 'ica', 'a', 'Ġdi', 'aga', ',', 'Ġxi', 'Ã±', 'e', 'âĢĻ', 'Ġc', 'adi', 'Ġgu', 'ini', 'inu', 'âĢĻ', 'Ġne', 'ĠâĢĶ', 'Â¿', 'oye', ',', 'Ġpor', 'ĠquÃ©', 'Ġno', 'Ġhab', 'lam', 'os', 'Ġy', 'Ġconv', 'ivi', '-', 'Ġgu', 'ida', 'ag', 'unu', 'âĢĻ'] ...`
- decoded: `que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…`

**GLM-5.2** — 43 tokens, round-trip ✅
- ids: `[591, 19572, 1959, 30065, 65, 3001, 64, 1853, 12460, 11, 37395, 5653, 68, 527, 272, 2767, 1675, 6591, 140103, 527, 834, 1959, 30065, 2253, 68, 11, 4154, 42046, 902, 6055, 150519, 379, 5686, 32666, 12, 140107, 351, 61815, 527, 502] ...`
- tokens: `['que', 'âĢĻ,', 'ĠâĢĶ', 'Â¿', 'b', 'ica', 'a', 'Ġdi', 'aga', ',', 'Ġxi', 'Ã±', 'e', 'âĢĻ', 'Ġc', 'adi', 'Ġgu', 'ini', 'inu', 'âĢĻ', 'Ġne', 'ĠâĢĶ', 'Â¿', 'oy', 'e', ',', 'Ġpor', 'ĠquÃ©', 'Ġno', 'Ġhab', 'lamos', 'Ġy', 'Ġconv', 'ivi', '-', 'Ġguida', 'ag', 'unu', 'âĢĻ', 'Ġj'] ...`
- decoded: `que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…`

**Kimi K2.6** — 44 tokens, round-trip ✅
- ids: `[913, 21251, 4275, 100667, 65, 5122, 64, 2694, 19793, 11, 51021, 13740, 68, 553, 275, 4496, 2607, 6978, 95033, 553, 891, 4275, 100667, 36930, 11, 12201, 1329, 1941, 1495, 9918, 14141, 580, 364, 11328, 47009, 12, 2607, 7667, 393, 99653] ...`
- tokens: `['que', 'âĢĻ,', 'ĠâĢĶ', 'Â¿', 'b', 'ica', 'a', 'Ġdi', 'aga', ',', 'Ġxi', 'Ã±', 'e', 'âĢĻ', 'Ġc', 'adi', 'Ġgu', 'ini', 'inu', 'âĢĻ', 'Ġne', 'ĠâĢĶ', 'Â¿', 'oye', ',', 'Ġpor', 'Ġqu', 'Ã©', 'Ġno', 'Ġhab', 'lam', 'os', 'Ġy', 'Ġconv', 'ivi', '-', 'Ġgu', 'ida', 'ag', 'unu'] ...`
- decoded: `que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…`

**NLLB-200** — 43 tokens, round-trip ❌
- ids: `[340, 3, 248079, 248059, 3, 249160, 181, 70758, 1118, 68, 248079, 3512, 11042, 3, 29, 500, 1396, 294, 2175, 3, 167, 248059, 3, 249160, 159055, 248079, 956, 12250, 254, 4976, 87708, 35, 55039, 356, 248105, 165008, 147, 1883, 3, 61] ...`
- tokens: `['▁que', '<unk>', ',', '▁', '<unk>', '¿', 'bi', 'caa', '▁dia', 'ga', ',', '▁xi', 'ñe', '<unk>', '▁c', 'adi', '▁gu', 'ini', 'inu', '<unk>', '▁ne', '▁', '<unk>', '¿', 'oye', ',', '▁por', '▁qué', '▁no', '▁hab', 'lamos', '▁y', '▁convi', 'vi', '-', '▁guida', 'ag', 'unu', '<unk>', '▁j'] ...`
- decoded: `que<unk>, <unk>¿bicaa diaga, xiñe<unk> cadi guiniinu<unk> ne <unk>¿oye, por qué no hablamos y conviv…`

**ByT5 (pure byte-level)** — 119 tokens, round-trip ✅
- ids: `[116, 120, 104, 229, 131, 156, 47, 35, 229, 131, 151, 197, 194, 101, 108, 102, 100, 100, 35, 103, 108, 100, 106, 100, 47, 35, 123, 108, 198, 180, 104, 229, 131, 156, 35, 102, 100, 103, 108, 35] ...`
- tokens: `['q', 'u', 'e', 'â', '\x80', '\x99', ',', ' ', 'â', '\x80', '\x94', 'Â', '¿', 'b', 'i', 'c', 'a', 'a', ' ', 'd', 'i', 'a', 'g', 'a', ',', ' ', 'x', 'i', 'Ã', '±', 'e', 'â', '\x80', '\x99', ' ', 'c', 'a', 'd', 'i', ' '] ...`
- decoded: `que’, —¿bicaa diaga, xiñe’ cadi guiniinu’ ne —¿oye, por qué no hablamos y convivi- guidaagunu’ jni g…`

---
### zaa — Titsaꞌ

**Source text (first 100 chars):**
> ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …

**Tachiwin (ours)** — 31 tokens, round-trip ✅
- ids: `[40411, 7279, 2012, 7304, 829, 35374, 540, 1380, 18088, 53100, 10106, 36923, 22047, 616, 2497, 1380, 18088, 53100, 10106, 653, 2147, 6113, 561, 829, 1387, 653, 2147, 356, 56423, 2497, 1506]`
- tokens: `['akeâĢĻ', 'Ġbar', 'anĠk', 'anĠb', 'aĠy', 'oĠxnez', 'eĠ', 'lat', 'jĠy', 'ell-', 'liw', 'ĠganĠ', 'zuĠ', 'ak', 'en,Ġ', 'lat', 'jĠy', 'ell-', 'liw', 'Ġx', 'henĠ', 'kaâĢĻ', 'Ġn', 'aĠy', 'ell', 'Ġx', 'henĠ', 'k', 'eĠsit', 'en,Ġ', 'âĢ¦']`
- decoded: `ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …`

**GPT-2** — 44 tokens, round-trip ✅
- ids: `[539, 447, 247, 2318, 272, 43998, 26605, 27406, 2124, 710, 2736, 3042, 73, 28946, 12, 4528, 86, 308, 272, 1976, 84, 257, 3464, 11, 3042, 73, 28946, 12, 4528, 86, 2124, 831, 38387, 447, 247, 12385, 28946, 2124, 831, 885] ...`
- tokens: `['ake', 'âĢ', 'Ļ', 'Ġbar', 'an', 'Ġkan', 'Ġba', 'Ġyo', 'Ġx', 'ne', 'ze', 'Ġlat', 'j', 'Ġyell', '-', 'li', 'w', 'Ġg', 'an', 'Ġz', 'u', 'Ġa', 'ken', ',', 'Ġlat', 'j', 'Ġyell', '-', 'li', 'w', 'Ġx', 'hen', 'Ġka', 'âĢ', 'Ļ', 'Ġna', 'Ġyell', 'Ġx', 'hen', 'Ġke'] ...`
- decoded: `ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 38 tokens, round-trip ✅
- ids: `[731, 529, 3703, 276, 13728, 13081, 30596, 865, 818, 3059, 6987, 73, 65413, 76646, 86, 25893, 6529, 264, 2779, 11, 6987, 73, 65413, 76646, 86, 865, 12301, 16909, 529, 4415, 65413, 865, 12301, 2004, 2503, 268, 11, 4696]`
- tokens: `['ake', '’', ' bar', 'an', ' kan', ' ba', ' yo', ' x', 'ne', 'ze', ' lat', 'j', ' yell', '-li', 'w', ' gan', ' zu', ' a', 'ken', ',', ' lat', 'j', ' yell', '-li', 'w', ' x', 'hen', ' ka', '’', ' na', ' yell', ' x', 'hen', ' ke', ' sit', 'en', ',', ' …']`
- decoded: `ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …`

**GPT-4o / GPT-5.x (o200k_base)** — 37 tokens, round-trip ✅
- ids: `[814, 438, 3608, 270, 3163, 3079, 7243, 1215, 161957, 4029, 73, 122275, 55908, 86, 8265, 2434, 261, 2144, 11, 4029, 73, 122275, 55908, 86, 1215, 5447, 1908, 438, 898, 122275, 1215, 5447, 1610, 2353, 262, 11, 3762]`
- tokens: `['ake', '’', ' bar', 'an', ' kan', ' ba', ' yo', ' x', 'neze', ' lat', 'j', ' yell', '-li', 'w', ' gan', ' zu', ' a', 'ken', ',', ' lat', 'j', ' yell', '-li', 'w', ' x', 'hen', ' ka', '’', ' na', ' yell', ' x', 'hen', ' ke', ' sit', 'en', ',', ' …']`
- decoded: `ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …`

**Gemma 4** — 37 tokens, round-trip ✅
- ids: `[873, 236858, 3029, 508, 7144, 5394, 12385, 1123, 193356, 4115, 236804, 110954, 236772, 91708, 13494, 3818, 496, 3146, 236764, 4115, 236804, 110954, 236772, 91708, 1123, 789, 5361, 236858, 1784, 110954, 1123, 789, 1596, 2178, 501, 236764, 7881]`
- tokens: `['ake', '’', '▁bar', 'an', '▁kan', '▁ba', '▁yo', '▁x', 'neze', '▁lat', 'j', '▁yell', '-', 'liw', '▁gan', '▁zu', '▁a', 'ken', ',', '▁lat', 'j', '▁yell', '-', 'liw', '▁x', 'hen', '▁ka', '’', '▁na', '▁yell', '▁x', 'hen', '▁ke', '▁sit', 'en', ',', '▁…']`
- decoded: `ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …`

**Meta Muse Glimmer** — 37 tokens, round-trip ✅
- ids: `[980, 524, 4157, 270, 5172, 4783, 18686, 831, 588, 1374, 5750, 86, 173721, 25, 48737, 12012, 2440, 262, 2691, 24, 5750, 86, 173721, 25, 48737, 831, 1824, 5233, 524, 1181, 173721, 831, 1824, 2110, 198206, 24, 4410]`
- tokens: `['ake', 'âĢĻ', 'Ġbar', 'an', 'Ġkan', 'Ġba', 'Ġyo', 'Ġx', 'ne', 'ze', 'Ġlat', 'j', 'Ġyell', '-', 'liw', 'Ġgan', 'Ġzu', 'Ġa', 'ken', ',', 'Ġlat', 'j', 'Ġyell', '-', 'liw', 'Ġx', 'hen', 'Ġka', 'âĢĻ', 'Ġna', 'Ġyell', 'Ġx', 'hen', 'Ġke', 'Ġsiten', ',', 'ĠâĢ¦']`
- decoded: `ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …`

**Mistral Large 3** — 32 tokens, round-trip ❌
- ids: `[2082, 3947, 53927, 20250, 3155, 1546, 13124, 1269, 1106, 1121, 1522, 50717, 1119, 2418, 8966, 14418, 1044, 12902, 1106, 1121, 1522, 50717, 59859, 5583, 4537, 1417, 1522, 1120, 5583, 19622, 6098, 1044]`
- tokens: `['ake', 'bar', 'ankan', 'bay', 'ox', 'ne', 'zel', 'at', 'j', 'y', 'ell', '-li', 'w', 'gan', 'zu', 'aken', ',', 'lat', 'j', 'y', 'ell', '-li', 'wx', 'hen', 'kan', 'ay', 'ell', 'x', 'hen', 'kes', 'iten', ',']`
- decoded: `akebarankanbayoxnezelatjyell-liwganzuaken,latjyell-liwxhenkanayellxhenkesiten,`

**Qwen3.8** — 37 tokens, round-trip ✅
- ids: `[706, 515, 3498, 276, 13035, 12422, 28534, 830, 158573, 6630, 73, 62142, 72968, 86, 24064, 6194, 264, 2625, 11, 6630, 73, 62142, 72968, 86, 830, 11689, 16017, 515, 4176, 62142, 830, 11689, 1895, 2364, 268, 11, 4444]`
- tokens: `['ake', 'âĢĻ', 'Ġbar', 'an', 'Ġkan', 'Ġba', 'Ġyo', 'Ġx', 'neze', 'Ġlat', 'j', 'Ġyell', '-li', 'w', 'Ġgan', 'Ġzu', 'Ġa', 'ken', ',', 'Ġlat', 'j', 'Ġyell', '-li', 'w', 'Ġx', 'hen', 'Ġka', 'âĢĻ', 'Ġna', 'Ġyell', 'Ġx', 'hen', 'Ġke', 'Ġsit', 'en', ',', 'ĠâĢ¦']`
- decoded: `ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …`

**DeepSeek-V4-Flash** — 38 tokens, round-trip ✅
- ids: `[877, 442, 4758, 276, 11148, 15489, 48748, 1527, 803, 2317, 6059, 76, 81374, 55511, 89, 30486, 5751, 260, 4490, 14, 6059, 76, 81374, 55511, 89, 1527, 690, 9806, 442, 3119, 81374, 1527, 690, 2124, 10434, 267, 14, 5532]`
- tokens: `['ake', 'âĢĻ', 'Ġbar', 'an', 'Ġkan', 'Ġba', 'Ġyo', 'Ġx', 'ne', 'ze', 'Ġlat', 'j', 'Ġyell', '-li', 'w', 'Ġgan', 'Ġzu', 'Ġa', 'ken', ',', 'Ġlat', 'j', 'Ġyell', '-li', 'w', 'Ġx', 'hen', 'Ġka', 'âĢĻ', 'Ġna', 'Ġyell', 'Ġx', 'hen', 'Ġke', 'Ġsit', 'en', ',', 'ĠâĢ¦']`
- decoded: `ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …`

**GLM-5.2** — 38 tokens, round-trip ✅
- ids: `[726, 527, 3619, 276, 13413, 12783, 29385, 856, 811, 2986, 6844, 73, 63851, 74947, 86, 24775, 6395, 264, 2712, 11, 6844, 73, 63851, 74947, 86, 856, 12026, 16487, 527, 4317, 63851, 856, 12026, 1962, 2444, 268, 11, 4593]`
- tokens: `['ake', 'âĢĻ', 'Ġbar', 'an', 'Ġkan', 'Ġba', 'Ġyo', 'Ġx', 'ne', 'ze', 'Ġlat', 'j', 'Ġyell', '-li', 'w', 'Ġgan', 'Ġzu', 'Ġa', 'ken', ',', 'Ġlat', 'j', 'Ġyell', '-li', 'w', 'Ġx', 'hen', 'Ġka', 'âĢĻ', 'Ġna', 'Ġyell', 'Ġx', 'hen', 'Ġke', 'Ġsit', 'en', ',', 'ĠâĢ¦']`
- decoded: `ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …`

**Kimi K2.6** — 38 tokens, round-trip ✅
- ids: `[898, 553, 5444, 279, 36892, 23163, 35064, 1288, 1419, 4805, 17475, 73, 149514, 109268, 86, 53112, 23586, 261, 5279, 11, 17475, 73, 149514, 109268, 86, 1288, 907, 12859, 553, 7915, 149514, 1288, 907, 2591, 3658, 271, 11, 13673]`
- tokens: `['ake', 'âĢĻ', 'Ġbar', 'an', 'Ġkan', 'Ġba', 'Ġyo', 'Ġx', 'ne', 'ze', 'Ġlat', 'j', 'Ġyell', '-li', 'w', 'Ġgan', 'Ġzu', 'Ġa', 'ken', ',', 'Ġlat', 'j', 'Ġyell', '-li', 'w', 'Ġx', 'hen', 'Ġka', 'âĢĻ', 'Ġna', 'Ġyell', 'Ġx', 'hen', 'Ġke', 'Ġsit', 'en', ',', 'ĠâĢ¦']`
- decoded: `ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …`

**NLLB-200** — 35 tokens, round-trip ❌
- ids: `[4792, 3, 174819, 399, 161, 533, 397, 63118, 6896, 248086, 27239, 248105, 27610, 2681, 1932, 285, 11, 248079, 6896, 248086, 27239, 248105, 27610, 397, 3474, 99, 3, 62, 27239, 397, 3474, 264, 152938, 248079, 622]`
- tokens: `['▁ake', '<unk>', '▁baran', '▁kan', '▁ba', '▁yo', '▁x', 'neze', '▁lat', 'j', '▁yell', '-', 'liw', '▁gan', '▁zu', '▁ak', 'en', ',', '▁lat', 'j', '▁yell', '-', 'liw', '▁x', 'hen', '▁ka', '<unk>', '▁na', '▁yell', '▁x', 'hen', '▁ke', '▁siten', ',', '▁...']`
- decoded: `ake<unk> baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka<unk> na yell xhen ke…`

**ByT5 (pure byte-level)** — 107 tokens, round-trip ✅
- ids: `[100, 110, 104, 229, 131, 156, 35, 101, 100, 117, 100, 113, 35, 110, 100, 113, 35, 101, 100, 35, 124, 114, 35, 123, 113, 104, 125, 104, 35, 111, 100, 119, 109, 35, 124, 104, 111, 111, 48, 111] ...`
- tokens: `['a', 'k', 'e', 'â', '\x80', '\x99', ' ', 'b', 'a', 'r', 'a', 'n', ' ', 'k', 'a', 'n', ' ', 'b', 'a', ' ', 'y', 'o', ' ', 'x', 'n', 'e', 'z', 'e', ' ', 'l', 'a', 't', 'j', ' ', 'y', 'e', 'l', 'l', '-', 'l'] ...`
- decoded: `ake’ baran kan ba yo xneze latj yell-liw gan zu aken, latj yell-liw xhen ka’ na yell xhen ke siten, …`

---
### zpr — Diste’

**Source text (first 100 chars):**
> Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…

**Tachiwin (ours)** — 33 tokens, round-trip ✅
- ids: `[315, 1537, 25298, 3422, 364, 817, 1538, 9523, 999, 6407, 3049, 2937, 6970, 2142, 707, 5988, 12261, 1045, 25463, 798, 3674, 598, 988, 937, 4710, 721, 44454, 2395, 605, 665, 58921, 42707, 1506]`
- tokens: `['B', 'lab', 'ĠloĠy', 'etsĠ', 's', 'aĠb', 'ki', 'eĠku', 'anĠn', 'lix', 'nab', 'aĠN', 'Ã¡Ġng', 'Ã³Ġn', 'ku', 'Ã¡l', 'Ã³Ġr', 'eĠm', 'enĠnd', 'ach', 'Ã©Ġt', 'il', '.ĠN', 'Ã¡Ġn', 'tÃ©', 'Ġr', 'eĠchen', 'laĠn', 'di', 'ed', 'Ġndut', 'itaĠn', 'âĢ¦']`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

**GPT-2** — 50 tokens, round-trip ✅
- ids: `[3629, 397, 2376, 331, 1039, 473, 275, 49375, 479, 7258, 299, 75, 844, 77, 15498, 399, 6557, 23370, 10205, 299, 23063, 6557, 75, 10205, 302, 1450, 299, 67, 620, 2634, 21502, 13, 399, 6557, 299, 83, 2634, 302, 269, 831] ...`
- tokens: `['Bl', 'ab', 'Ġlo', 'Ġy', 'ets', 'Ġsa', 'Ġb', 'kie', 'Ġk', 'uan', 'Ġn', 'l', 'ix', 'n', 'aba', 'ĠN', 'Ã¡', 'Ġng', 'Ã³', 'Ġn', 'ku', 'Ã¡', 'l', 'Ã³', 'Ġre', 'Ġmen', 'Ġn', 'd', 'ach', 'Ã©', 'Ġtil', '.', 'ĠN', 'Ã¡', 'Ġn', 't', 'Ã©', 'Ġre', 'Ġc', 'hen'] ...`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 44 tokens, round-trip ✅
- ids: `[5028, 370, 781, 379, 1441, 829, 293, 31422, 597, 10602, 308, 15401, 77, 12273, 452, 1995, 7933, 1832, 308, 12407, 19540, 1832, 312, 3026, 15953, 613, 978, 10478, 13, 452, 1995, 32512, 978, 312, 523, 268, 4355, 15953, 1142, 15953] ...`
- tokens: `['Bl', 'ab', ' lo', ' y', 'ets', ' sa', ' b', 'kie', ' k', 'uan', ' n', 'lix', 'n', 'aba', ' N', 'á', ' ng', 'ó', ' n', 'ku', 'ál', 'ó', ' re', ' men', ' nd', 'ach', 'é', ' til', '.', ' N', 'á', ' nt', 'é', ' re', ' ch', 'en', 'la', ' nd', 'ied', ' nd'] ...`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

**GPT-4o / GPT-5.x (o200k_base)** — 40 tokens, round-trip ✅
- ids: `[5904, 378, 1445, 342, 1719, 880, 287, 51201, 2556, 270, 44724, 1128, 77, 4216, 104298, 1657, 531, 297, 4159, 178814, 322, 1966, 5914, 678, 377, 3453, 13, 104298, 7646, 377, 322, 117480, 1675, 5914, 1165, 5914, 339, 2580, 297, 1131]`
- tokens: `['Bl', 'ab', ' lo', ' y', 'ets', ' sa', ' b', 'kie', ' ku', 'an', ' nl', 'ix', 'n', 'aba', ' Ná', ' ng', 'ó', ' n', 'ku', 'áló', ' re', ' men', ' nd', 'ach', 'é', ' til', '.', ' Ná', ' nt', 'é', ' re', ' chen', 'la', ' nd', 'ied', ' nd', 'ut', 'ita', ' n', '…']`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[3508, 596, 1510, 570, 1713, 890, 518, 30673, 620, 5751, 94679, 1205, 236749, 6525, 108644, 3375, 236916, 538, 4581, 112130, 544, 1758, 19783, 813, 236859, 7258, 236761, 108644, 50966, 236859, 544, 81711, 2149, 19783, 1178, 19783, 550, 2665, 538, 237064]`
- tokens: `['Bl', 'ab', '▁lo', '▁y', 'ets', '▁sa', '▁b', 'kie', '▁k', 'uan', '▁nl', 'ix', 'n', 'aba', '▁Ná', '▁ng', 'ó', '▁n', 'ku', 'áló', '▁re', '▁men', '▁nd', 'ach', 'é', '▁til', '.', '▁Ná', '▁nt', 'é', '▁re', '▁chen', 'la', '▁nd', 'ied', '▁nd', 'ut', 'ita', '▁n', '…']`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[3714, 378, 1090, 386, 1764, 1196, 297, 22421, 383, 5349, 307, 19525, 90, 6330, 151390, 1306, 507, 307, 3564, 76486, 348, 1814, 13357, 680, 397, 5729, 26, 151390, 307, 14732, 348, 148995, 1717, 13357, 1190, 13357, 318, 2634, 307, 1456]`
- tokens: `['Bl', 'ab', 'Ġlo', 'Ġy', 'ets', 'Ġsa', 'Ġb', 'kie', 'Ġk', 'uan', 'Ġn', 'lix', 'n', 'aba', 'ĠNÃ¡', 'Ġng', 'Ã³', 'Ġn', 'ku', 'Ã¡lÃ³', 'Ġre', 'Ġmen', 'Ġnd', 'ach', 'Ã©', 'Ġtil', '.', 'ĠNÃ¡', 'Ġn', 'tÃ©', 'Ġre', 'Ġchen', 'la', 'Ġnd', 'ied', 'Ġnd', 'ut', 'ita', 'Ġn', 'âĢ¦']`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

**Mistral Large 3** — 37 tokens, round-trip ❌
- ids: `[5855, 22259, 48560, 2053, 1401, 36767, 4106, 1980, 29317, 1110, 4278, 1078, 1225, 1716, 1243, 1110, 4106, 1225, 1108, 1243, 1273, 2976, 1298, 1664, 1233, 2676, 8787, 1225, 1684, 1233, 1273, 5299, 2432, 2014, 1298, 1341, 25580]`
- tokens: `['Bl', 'ablo', 'yet', 'ss', 'ab', 'kie', 'ku', 'ann', 'lix', 'n', 'aba', 'N', 'á', 'ng', 'ó', 'n', 'ku', 'á', 'l', 'ó', 're', 'men', 'nd', 'ach', 'é', 'til', '.N', 'á', 'nt', 'é', 're', 'chen', 'land', 'ied', 'nd', 'ut', 'itan']`
- decoded: `BlabloyetssabkiekuannlixnabaNángónkuálóremenndachétil.Nántérechenlandiedndutitan`

**Qwen3.8** — 40 tokens, round-trip ✅
- ids: `[4764, 365, 750, 374, 1367, 796, 292, 29334, 580, 10077, 307, 14613, 77, 11663, 200332, 7531, 1731, 307, 11788, 191096, 311, 2859, 15124, 595, 933, 9960, 13, 200332, 30379, 933, 311, 235476, 4120, 15124, 1086, 15124, 330, 6059, 307, 1873]`
- tokens: `['Bl', 'ab', 'Ġlo', 'Ġy', 'ets', 'Ġsa', 'Ġb', 'kie', 'Ġk', 'uan', 'Ġn', 'lix', 'n', 'aba', 'ĠNÃ¡', 'Ġng', 'Ã³', 'Ġn', 'ku', 'Ã¡lÃ³', 'Ġre', 'Ġmen', 'Ġnd', 'ach', 'Ã©', 'Ġtil', '.', 'ĠNÃ¡', 'Ġnt', 'Ã©', 'Ġre', 'Ġchen', 'la', 'Ġnd', 'ied', 'Ġnd', 'ut', 'ita', 'Ġn', 'âĢ¦']`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

**DeepSeek-V4-Flash** — 44 tokens, round-trip ✅
- ids: `[7886, 425, 3330, 383, 1697, 826, 291, 35385, 473, 7243, 108671, 1423, 80, 14566, 471, 973, 16819, 1109, 313, 6648, 8518, 1109, 322, 2420, 39350, 756, 619, 12952, 16, 471, 973, 86578, 619, 322, 274, 690, 4558, 39350, 1199, 39350] ...`
- tokens: `['Bl', 'ab', 'Ġlo', 'Ġy', 'ets', 'Ġsa', 'Ġb', 'kie', 'Ġk', 'uan', 'Ġnl', 'ix', 'n', 'aba', 'ĠN', 'Ã¡', 'Ġng', 'Ã³', 'Ġn', 'ku', 'Ã¡l', 'Ã³', 'Ġre', 'Ġmen', 'Ġnd', 'ach', 'Ã©', 'Ġtil', '.', 'ĠN', 'Ã¡', 'Ġnt', 'Ã©', 'Ġre', 'Ġc', 'hen', 'la', 'Ġnd', 'ied', 'Ġnd'] ...`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

**GLM-5.2** — 43 tokens, round-trip ✅
- ids: `[4923, 370, 775, 379, 1415, 822, 293, 30205, 595, 10381, 308, 15039, 77, 11998, 451, 1953, 7777, 1794, 308, 12127, 146674, 312, 2953, 15569, 610, 963, 10261, 13, 451, 1953, 31281, 963, 312, 521, 268, 4260, 15569, 1122, 15569, 332] ...`
- tokens: `['Bl', 'ab', 'Ġlo', 'Ġy', 'ets', 'Ġsa', 'Ġb', 'kie', 'Ġk', 'uan', 'Ġn', 'lix', 'n', 'aba', 'ĠN', 'Ã¡', 'Ġng', 'Ã³', 'Ġn', 'ku', 'Ã¡lÃ³', 'Ġre', 'Ġmen', 'Ġnd', 'ach', 'Ã©', 'Ġtil', '.', 'ĠN', 'Ã¡', 'Ġnt', 'Ã©', 'Ġre', 'Ġch', 'en', 'la', 'Ġnd', 'ied', 'Ġnd', 'ut'] ...`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

**Kimi K2.6** — 43 tokens, round-trip ✅
- ids: `[7919, 424, 3706, 364, 2088, 1271, 291, 132267, 718, 14393, 49204, 1274, 77, 19226, 575, 3187, 14816, 3752, 326, 15759, 31951, 3752, 333, 6407, 19997, 959, 1941, 25519, 13, 575, 3187, 47598, 1941, 333, 123671, 7288, 19997, 1629, 19997, 358] ...`
- tokens: `['Bl', 'ab', 'Ġlo', 'Ġy', 'ets', 'Ġsa', 'Ġb', 'kie', 'Ġk', 'uan', 'Ġnl', 'ix', 'n', 'aba', 'ĠN', 'Ã¡', 'Ġng', 'Ã³', 'Ġn', 'ku', 'Ã¡l', 'Ã³', 'Ġre', 'Ġmen', 'Ġnd', 'ach', 'Ã©', 'Ġtil', '.', 'ĠN', 'Ã¡', 'Ġnt', 'Ã©', 'Ġre', 'Ġchen', 'la', 'Ġnd', 'ied', 'Ġnd', 'ut'] ...`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

**NLLB-200** — 36 tokens, round-trip ❌
- ids: `[114, 3064, 437, 35, 1662, 127, 16, 41260, 100472, 5, 107080, 169, 103, 20805, 27313, 35581, 110529, 272, 439, 2850, 9732, 542, 248075, 20805, 1006, 248132, 272, 67204, 15, 964, 76, 490, 105, 345, 5, 284]`
- tokens: `['▁B', 'lab', '▁lo', '▁y', 'ets', '▁sa', '▁b', 'kie', '▁kuan', '▁n', 'lix', 'na', 'ba', '▁Ná', '▁ngó', '▁nku', 'áló', '▁re', '▁men', '▁nda', 'ché', '▁til', '.', '▁Ná', '▁nt', 'é', '▁re', '▁chen', 'la', '▁ndi', 'ed', '▁nd', 'ut', 'ita', '▁n', '...']`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

**ByT5 (pure byte-level)** — 110 tokens, round-trip ✅
- ids: `[69, 111, 100, 101, 35, 111, 114, 35, 124, 104, 119, 118, 35, 118, 100, 35, 101, 110, 108, 104, 35, 110, 120, 100, 113, 35, 113, 111, 108, 123, 113, 100, 101, 100, 35, 81, 198, 164, 35, 113] ...`
- tokens: `['B', 'l', 'a', 'b', ' ', 'l', 'o', ' ', 'y', 'e', 't', 's', ' ', 's', 'a', ' ', 'b', 'k', 'i', 'e', ' ', 'k', 'u', 'a', 'n', ' ', 'n', 'l', 'i', 'x', 'n', 'a', 'b', 'a', ' ', 'N', 'Ã', '¡', ' ', 'n'] ...`
- decoded: `Blab lo yets sa bkie kuan nlixnaba Ná ngó nkuáló re men ndaché til. Ná nté re chenla ndied ndutita n…`

---
### zai — Diidxazá

**Source text (first 100 chars):**
> I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…

**Tachiwin (ours)** — 29 tokens, round-trip ✅
- ids: `[322, 3055, 3759, 1965, 1030, 11259, 6453, 3199, 910, 29330, 27288, 20125, 721, 946, 1041, 678, 820, 2731, 746, 24078, 9260, 725, 22243, 756, 820, 2507, 10910, 48383, 38085]`
- tokens: `['I', '.ĠG', 'uniĠ', 'cab', 'eĠd', 'xiiÃ±', 'aâĢĻĠn', 'eĠcu', 'eâĢĻ', 'ĠcabeĠ', 'diidxaâĢĻ', 'ĠbiaâĢĻ', 'Ġr', 'aĠr', 'ug', 'and', 'aĠx', 'tip', 'aâĢĻ', 'ĠxtiâĢĻ', 'Ġcab', 'e,Ġ', 'huax', 'aĠp', 'aĠx', 'iĠgu', 'iniâĢĻ', 'ĠcaĠx', 'aâĢ¦']`
- decoded: `I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…`

**GPT-2** — 58 tokens, round-trip ✅
- ids: `[40, 13, 6748, 72, 269, 11231, 44332, 4178, 30644, 447, 247, 497, 28381, 447, 247, 269, 11231, 2566, 312, 27865, 447, 247, 275, 544, 447, 247, 2179, 14477, 5282, 220, 742, 541, 64, 447, 247, 220, 742, 72, 447, 247] ...`
- tokens: `['I', '.', 'ĠGun', 'i', 'Ġc', 'abe', 'Ġdx', 'ii', 'Ã±a', 'âĢ', 'Ļ', 'Ġne', 'Ġcue', 'âĢ', 'Ļ', 'Ġc', 'abe', 'Ġdi', 'id', 'xa', 'âĢ', 'Ļ', 'Ġb', 'ia', 'âĢ', 'Ļ', 'Ġra', 'Ġrug', 'anda', 'Ġ', 'xt', 'ip', 'a', 'âĢ', 'Ļ', 'Ġ', 'xt', 'i', 'âĢ', 'Ļ'] ...`
- decoded: `I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 43 tokens, round-trip ✅
- ids: `[40, 13, 480, 16080, 58879, 14142, 3893, 18829, 529, 841, 50498, 529, 58879, 1891, 6495, 64, 529, 293, 689, 529, 15473, 29742, 10018, 865, 13446, 64, 529, 865, 10462, 529, 58879, 11, 34065, 710, 64, 7251, 38690, 1709, 6729, 529] ...`
- tokens: `['I', '.', ' G', 'uni', ' cabe', ' dx', 'ii', 'ña', '’', ' ne', ' cue', '’', ' cabe', ' di', 'idx', 'a', '’', ' b', 'ia', '’', ' ra', ' rug', 'anda', ' x', 'tip', 'a', '’', ' x', 'ti', '’', ' cabe', ',', ' hu', 'ax', 'a', ' pa', ' xi', ' gu', 'ini', '’'] ...`
- decoded: `I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…`

**GPT-4o / GPT-5.x (o200k_base)** — 40 tokens, round-trip ✅
- ids: `[40, 13, 499, 6500, 24487, 29472, 3573, 15169, 438, 453, 82534, 438, 24487, 1320, 13196, 64, 438, 126974, 438, 4409, 21814, 4711, 58108, 21462, 438, 58108, 72, 438, 24487, 11, 5274, 91533, 2428, 26869, 1704, 2363, 438, 3268, 24817, 1131]`
- tokens: `['I', '.', ' G', 'uni', ' cabe', ' dx', 'ii', 'ña', '’', ' ne', ' cue', '’', ' cabe', ' di', 'idx', 'a', '’', ' bia', '’', ' ra', ' rug', 'anda', ' xt', 'ipa', '’', ' xt', 'i', '’', ' cabe', ',', ' hu', 'axa', ' pa', ' xi', ' gu', 'ini', '’', ' ca', ' xa', '…']`
- decoded: `I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[236777, 236761, 667, 9183, 34972, 20753, 3436, 10560, 236858, 770, 71514, 236858, 34972, 1001, 12251, 236746, 236858, 92026, 236858, 1459, 17558, 5928, 82458, 47051, 236858, 82458, 236747, 236858, 34972, 236764, 15810, 145129, 3306, 40702, 1533, 2818, 236858, 2146, 55036, 237064]`
- tokens: `['I', '.', '▁G', 'uni', '▁cabe', '▁dx', 'ii', 'ña', '’', '▁ne', '▁cue', '’', '▁cabe', '▁di', 'idx', 'a', '’', '▁bia', '’', '▁ra', '▁rug', 'anda', '▁xt', 'ipa', '’', '▁xt', 'i', '’', '▁cabe', ',', '▁hu', 'axa', '▁pa', '▁xi', '▁gu', 'ini', '’', '▁ca', '▁xa', '…']`
- decoded: `I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…`

**Meta Muse Glimmer** — 40 tokens, round-trip ✅
- ids: `[53, 26, 477, 7577, 27282, 16560, 2778, 16360, 524, 498, 89244, 524, 27282, 814, 14490, 77, 524, 98176, 524, 1288, 45027, 6416, 54728, 38620, 524, 54728, 85, 524, 27282, 24, 13108, 147446, 3091, 39010, 2439, 2529, 524, 2227, 35358, 1456]`
- tokens: `['I', '.', 'ĠG', 'uni', 'Ġcabe', 'Ġdx', 'ii', 'Ã±a', 'âĢĻ', 'Ġne', 'Ġcue', 'âĢĻ', 'Ġcabe', 'Ġdi', 'idx', 'a', 'âĢĻ', 'Ġbia', 'âĢĻ', 'Ġra', 'Ġrug', 'anda', 'Ġxt', 'ipa', 'âĢĻ', 'Ġxt', 'i', 'âĢĻ', 'Ġcabe', ',', 'Ġhu', 'axa', 'Ġpa', 'Ġxi', 'Ġgu', 'ini', 'âĢĻ', 'Ġca', 'Ġxa', 'âĢ¦']`
- decoded: `I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…`

**Mistral Large 3** — 34 tokens, round-trip ❌
- ids: `[1073, 8130, 1384, 1290, 1401, 117824, 4743, 1241, 1271, 2025, 1498, 1099, 1401, 11345, 26881, 1401, 6551, 1277, 1936, 6665, 1637, 44507, 1637, 1290, 5337, 1044, 17279, 2753, 1466, 2753, 8718, 1259, 2459, 28674]`
- tokens: `['I', '.G', 'un', 'ic', 'ab', 'edx', 'ii', 'ñ', 'an', 'ec', 'ue', 'c', 'ab', 'edi', 'idx', 'ab', 'iar', 'ar', 'ug', 'anda', 'xt', 'ipa', 'xt', 'ic', 'abe', ',', 'hu', 'ax', 'ap', 'ax', 'igu', 'in', 'ica', 'xa']`
- decoded: `I.Gunicabedxiiñanecuecabediidxabiararugandaxtipaxticabe,huaxapaxiguinicaxa`

**Qwen3.8** — 42 tokens, round-trip ✅
- ids: `[40, 13, 469, 15244, 55841, 13426, 3680, 17779, 515, 808, 47737, 515, 55841, 1789, 6160, 64, 515, 171300, 515, 14681, 27706, 9525, 830, 12763, 64, 515, 830, 9945, 515, 55841, 11, 31872, 686, 64, 6885, 36346, 1616, 6383, 515, 2093] ...`
- tokens: `['I', '.', 'ĠG', 'uni', 'Ġcabe', 'Ġdx', 'ii', 'Ã±a', 'âĢĻ', 'Ġne', 'Ġcue', 'âĢĻ', 'Ġcabe', 'Ġdi', 'idx', 'a', 'âĢĻ', 'Ġbia', 'âĢĻ', 'Ġra', 'Ġrug', 'anda', 'Ġx', 'tip', 'a', 'âĢĻ', 'Ġx', 'ti', 'âĢĻ', 'Ġcabe', ',', 'Ġhu', 'ax', 'a', 'Ġpa', 'Ġxi', 'Ġgu', 'ini', 'âĢĻ', 'Ġca'] ...`
- decoded: `I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…`

**DeepSeek-V4-Flash** — 43 tokens, round-trip ✅
- ids: `[43, 16, 489, 20809, 66863, 27707, 4268, 20529, 442, 522, 57281, 442, 66863, 1298, 329, 46219, 442, 291, 601, 442, 1163, 30246, 9345, 117033, 66676, 442, 117033, 75, 442, 66863, 14, 34847, 1325, 67, 2864, 44357, 1899, 4981, 442, 6488] ...`
- tokens: `['I', '.', 'ĠG', 'uni', 'Ġcabe', 'Ġdx', 'ii', 'Ã±a', 'âĢĻ', 'Ġne', 'Ġcue', 'âĢĻ', 'Ġcabe', 'Ġdi', 'id', 'xa', 'âĢĻ', 'Ġb', 'ia', 'âĢĻ', 'Ġra', 'Ġrug', 'anda', 'Ġxt', 'ipa', 'âĢĻ', 'Ġxt', 'i', 'âĢĻ', 'Ġcabe', ',', 'Ġhu', 'ax', 'a', 'Ġpa', 'Ġxi', 'Ġgu', 'ini', 'âĢĻ', 'Ġca'] ...`
- decoded: `I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…`

**GLM-5.2** — 42 tokens, round-trip ✅
- ids: `[40, 13, 479, 15693, 57384, 13813, 3808, 18295, 527, 834, 49081, 527, 57384, 1853, 6361, 64, 527, 144643, 527, 15110, 28540, 9812, 856, 13137, 64, 527, 856, 10246, 527, 57384, 11, 32808, 706, 64, 7106, 37395, 1675, 6591, 527, 2162] ...`
- tokens: `['I', '.', 'ĠG', 'uni', 'Ġcabe', 'Ġdx', 'ii', 'Ã±a', 'âĢĻ', 'Ġne', 'Ġcue', 'âĢĻ', 'Ġcabe', 'Ġdi', 'idx', 'a', 'âĢĻ', 'Ġbia', 'âĢĻ', 'Ġra', 'Ġrug', 'anda', 'Ġx', 'tip', 'a', 'âĢĻ', 'Ġx', 'ti', 'âĢĻ', 'Ġcabe', ',', 'Ġhu', 'ax', 'a', 'Ġpa', 'Ġxi', 'Ġgu', 'ini', 'âĢĻ', 'Ġca'] ...`
- decoded: `I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…`

**Kimi K2.6** — 46 tokens, round-trip ✅
- ids: `[40, 13, 603, 19555, 10546, 68, 26669, 6538, 42510, 553, 891, 82019, 553, 10546, 68, 2694, 12474, 64, 553, 291, 985, 553, 5011, 25542, 13892, 1288, 14094, 64, 553, 1288, 14098, 553, 10546, 68, 11, 42238, 1099, 64, 13484, 51021] ...`
- tokens: `['I', '.', 'ĠG', 'uni', 'Ġcab', 'e', 'Ġdx', 'ii', 'Ã±a', 'âĢĻ', 'Ġne', 'Ġcue', 'âĢĻ', 'Ġcab', 'e', 'Ġdi', 'idx', 'a', 'âĢĻ', 'Ġb', 'ia', 'âĢĻ', 'Ġra', 'Ġrug', 'anda', 'Ġx', 'tip', 'a', 'âĢĻ', 'Ġx', 'ti', 'âĢĻ', 'Ġcab', 'e', ',', 'Ġhu', 'ax', 'a', 'Ġpa', 'Ġxi'] ...`
- decoded: `I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…`

**NLLB-200** — 41 tokens, round-trip ❌
- ids: `[117, 248075, 212, 1344, 59961, 13, 39910, 3918, 3, 167, 155811, 3, 59961, 150, 85, 1285, 3, 8906, 3, 409, 20853, 1273, 397, 54, 273, 3, 397, 54, 3, 59961, 248079, 21864, 1285, 308, 3512, 1396, 294, 3, 771, 3367] ...`
- tokens: `['▁I', '.', '▁G', 'uni', '▁cabe', '▁d', 'xii', 'ña', '<unk>', '▁ne', '▁cue', '<unk>', '▁cabe', '▁di', 'id', 'xa', '<unk>', '▁bia', '<unk>', '▁ra', '▁rug', 'anda', '▁x', 'ti', 'pa', '<unk>', '▁x', 'ti', '<unk>', '▁cabe', ',', '▁hua', 'xa', '▁pa', '▁xi', '▁gu', 'ini', '<unk>', '▁ca', '▁xa'] ...`
- decoded: `I. Guni cabe dxiiña<unk> ne cue<unk> cabe diidxa<unk> bia<unk> ra ruganda xtipa<unk> xti<unk> cabe, …`

**ByT5 (pure byte-level)** — 118 tokens, round-trip ✅
- ids: `[76, 49, 35, 74, 120, 113, 108, 35, 102, 100, 101, 104, 35, 103, 123, 108, 108, 198, 180, 100, 229, 131, 156, 35, 113, 104, 35, 102, 120, 104, 229, 131, 156, 35, 102, 100, 101, 104, 35, 103] ...`
- tokens: `['I', '.', ' ', 'G', 'u', 'n', 'i', ' ', 'c', 'a', 'b', 'e', ' ', 'd', 'x', 'i', 'i', 'Ã', '±', 'a', 'â', '\x80', '\x99', ' ', 'n', 'e', ' ', 'c', 'u', 'e', 'â', '\x80', '\x99', ' ', 'c', 'a', 'b', 'e', ' ', 'd'] ...`
- decoded: `I. Guni cabe dxiiña’ ne cue’ cabe diidxa’ bia’ ra ruganda xtipa’ xti’ cabe, huaxa pa xi guini’ ca xa…`

---
### zoc — Tzunitzame

**Source text (first 100 chars):**
> Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…

**Tachiwin (ours)** — 38 tokens, round-trip ✅
- ids: `[2470, 596, 38571, 11517, 2144, 559, 359, 368, 838, 889, 1091, 370, 6896, 44705, 27651, 8346, 3121, 1049, 8993, 3212, 51252, 862, 1431, 596, 11120, 960, 878, 578, 725, 1799, 5403, 561, 672, 752, 729, 1402, 2301, 1506]`
- tokens: `['Ts', 'am', 'jaĠw', 'aĠmin', 'uĠc', '.Ġ', 'n', 'w', 'aÃ±', 'iĠk', 'ast', 'y', 'e.ĠN', 'Ã¸sĠ', 'tsam', 'jay', 'uĠw', 'ayĠ', 'muj', 'Ġmin', 'uĠmo', 'sa', 'yĠj', 'am', 'aĠpo', 'ya', 'isĠ', 'Ã±', 'e,Ġ', 'may', 'kay', 'Ġn', 'ant', 'su', 'oj', 'moĠ', 'wa', 'âĢ¦']`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

**GPT-2** — 48 tokens, round-trip ✅
- ids: `[33758, 321, 6592, 2082, 949, 84, 269, 13, 299, 10247, 12654, 72, 479, 459, 5948, 13, 399, 24172, 82, 256, 37687, 33708, 84, 835, 285, 23577, 949, 84, 10867, 323, 474, 1689, 279, 726, 15152, 6184, 109, 68, 11, 743] ...`
- tokens: `['Ts', 'am', 'ja', 'Ġwa', 'Ġmin', 'u', 'Ġc', '.', 'Ġn', 'wa', 'Ã±', 'i', 'Ġk', 'ast', 'ye', '.', 'ĠN', 'Ã¸', 's', 'Ġt', 'sam', 'jay', 'u', 'Ġway', 'Ġm', 'uj', 'Ġmin', 'u', 'Ġmos', 'ay', 'Ġj', 'ama', 'Ġp', 'oy', 'ais', 'ĠÃ', '±', 'e', ',', 'Ġmay'] ...`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 48 tokens, round-trip ✅
- ids: `[51, 47096, 5697, 10667, 1332, 84, 272, 13, 308, 10196, 5771, 72, 597, 561, 9188, 13, 452, 6282, 82, 10814, 309, 71137, 84, 1648, 27937, 1332, 84, 23518, 352, 503, 3105, 281, 2303, 2852, 1717, 109, 68, 11, 1253, 74] ...`
- tokens: `['T', 'sam', 'ja', ' wa', ' min', 'u', ' c', '.', ' n', 'wa', 'ñ', 'i', ' k', 'ast', 'ye', '.', ' N', 'ø', 's', ' ts', 'am', 'jay', 'u', ' way', ' muj', ' min', 'u', ' mos', 'ay', ' j', 'ama', ' p', 'oy', 'ais', ' �', '�', 'e', ',', ' may', 'k'] ...`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

**GPT-4o / GPT-5.x (o200k_base)** — 37 tokens, round-trip ✅
- ids: `[51, 38982, 2067, 3123, 100465, 274, 13, 96496, 1871, 72, 62139, 2422, 13, 478, 63782, 93575, 73, 99597, 2006, 127361, 100465, 22644, 356, 129690, 275, 1107, 1873, 189813, 11, 1340, 150524, 297, 2027, 185164, 3690, 3123, 1131]`
- tokens: `['T', 'sam', 'ja', ' wa', ' minu', ' c', '.', ' nwa', 'ñ', 'i', ' kast', 'ye', '.', ' N', 'øs', ' tsam', 'j', 'ayu', ' way', ' muj', ' minu', ' mos', 'ay', ' jama', ' p', 'oy', 'ais', ' ñe', ',', ' may', 'kay', ' n', 'ants', 'uoj', 'mo', ' wa', '…']`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

**Gemma 4** — 41 tokens, round-trip ✅
- ids: `[236774, 27003, 2489, 6153, 175465, 505, 236761, 538, 3886, 237168, 236747, 117431, 3177, 236761, 646, 237465, 236751, 24696, 546, 65694, 236756, 1595, 16881, 175465, 19831, 571, 203945, 510, 1088, 2224, 131079, 236744, 236764, 1149, 4763, 538, 1639, 227446, 1289, 6153] ...`
- tokens: `['T', 'sam', 'ja', '▁wa', '▁minu', '▁c', '.', '▁n', 'wa', 'ñ', 'i', '▁kast', 'ye', '.', '▁N', 'ø', 's', '▁ts', 'am', 'jay', 'u', '▁way', '▁muj', '▁minu', '▁mos', 'ay', '▁jama', '▁p', 'oy', 'ais', '▁ñ', 'e', ',', '▁may', 'kay', '▁n', 'ants', 'uoj', 'mo', '▁wa'] ...`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

**Meta Muse Glimmer** — 41 tokens, round-trip ✅
- ids: `[64, 35941, 2085, 6635, 95925, 271, 26, 307, 2945, 2261, 85, 108434, 4593, 26, 448, 139755, 15588, 316, 86, 89229, 2845, 20205, 95925, 29098, 409, 493, 2587, 276, 1468, 1601, 131440, 81, 24, 1719, 139975, 307, 2034, 116013, 3615, 6635] ...`
- tokens: `['T', 'sam', 'ja', 'Ġwa', 'Ġminu', 'Ġc', '.', 'Ġn', 'wa', 'Ã±', 'i', 'Ġkast', 'ye', '.', 'ĠN', 'Ã¸s', 'Ġts', 'am', 'j', 'ayu', 'Ġway', 'Ġmuj', 'Ġminu', 'Ġmos', 'ay', 'Ġj', 'ama', 'Ġp', 'oy', 'ais', 'ĠÃ±', 'e', ',', 'Ġmay', 'kay', 'Ġn', 'ants', 'uoj', 'mo', 'Ġwa'] ...`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

**Mistral Large 3** — 39 tokens, round-trip ❌
- ids: `[1084, 43352, 47178, 7670, 2359, 6019, 4761, 1241, 1552, 1642, 6857, 8787, 1248, 23145, 1325, 1106, 90735, 2966, 5470, 1106, 2422, 1403, 1346, 1417, 37968, 1466, 2340, 2449, 1241, 1101, 1044, 22599, 1107, 1417, 65371, 1117, 3659, 1109, 12650]`
- tokens: `['T', 'sam', 'jaw', 'amin', 'uc', '.n', 'wa', 'ñ', 'ik', 'ast', 'ye', '.N', 'ø', 'sts', 'am', 'j', 'ayu', 'way', 'mu', 'j', 'min', 'um', 'os', 'ay', 'jam', 'ap', 'oy', 'ais', 'ñ', 'e', ',', 'may', 'k', 'ay', 'nants', 'u', 'oj', 'm', 'owa']`
- decoded: `Tsamjawaminuc.nwañikastye.Nøstsamjayuwaymujminumosayjamapoyaisñe,maykaynantsuojmowa`

**Qwen3.8** — 43 tokens, round-trip ✅
- ids: `[51, 44459, 5405, 10138, 198359, 272, 13, 307, 9696, 5476, 72, 210937, 8739, 13, 443, 159963, 10277, 308, 67665, 84, 1560, 25981, 198359, 21982, 347, 492, 2933, 280, 2181, 2694, 1624, 109, 68, 11, 1189, 74, 347, 307, 1720, 221502] ...`
- tokens: `['T', 'sam', 'ja', 'Ġwa', 'Ġminu', 'Ġc', '.', 'Ġn', 'wa', 'Ã±', 'i', 'Ġkast', 'ye', '.', 'ĠN', 'Ã¸s', 'Ġts', 'am', 'jay', 'u', 'Ġway', 'Ġmuj', 'Ġminu', 'Ġmos', 'ay', 'Ġj', 'ama', 'Ġp', 'oy', 'ais', 'ĠÃ', '±', 'e', ',', 'Ġmay', 'k', 'ay', 'Ġn', 'ants', 'uoj'] ...`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

**DeepSeek-V4-Flash** — 47 tokens, round-trip ✅
- ids: `[36660, 356, 5154, 8054, 1550, 87, 274, 16, 313, 5946, 5119, 75, 473, 648, 8863, 16, 471, 6308, 85, 30060, 356, 94143, 87, 1722, 37971, 1550, 87, 23577, 386, 597, 4699, 1159, 91, 3540, 110007, 71, 14, 1142, 77, 386] ...`
- tokens: `['Ts', 'am', 'ja', 'Ġwa', 'Ġmin', 'u', 'Ġc', '.', 'Ġn', 'wa', 'Ã±', 'i', 'Ġk', 'ast', 'ye', '.', 'ĠN', 'Ã¸', 's', 'Ġts', 'am', 'jay', 'u', 'Ġway', 'Ġmuj', 'Ġmin', 'u', 'Ġmos', 'ay', 'Ġj', 'ama', 'Ġpo', 'y', 'ais', 'ĠÃ±', 'e', ',', 'Ġmay', 'k', 'ay'] ...`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

**GLM-5.2** — 48 tokens, round-trip ✅
- ids: `[51, 45718, 5580, 10445, 1308, 84, 272, 13, 308, 9986, 5653, 72, 595, 559, 9008, 13, 451, 6151, 82, 10586, 309, 69515, 84, 1616, 26753, 1308, 84, 22627, 352, 502, 3029, 281, 2253, 2782, 1683, 109, 68, 11, 1231, 74] ...`
- tokens: `['T', 'sam', 'ja', 'Ġwa', 'Ġmin', 'u', 'Ġc', '.', 'Ġn', 'wa', 'Ã±', 'i', 'Ġk', 'ast', 'ye', '.', 'ĠN', 'Ã¸', 's', 'Ġts', 'am', 'jay', 'u', 'Ġway', 'Ġmuj', 'Ġmin', 'u', 'Ġmos', 'ay', 'Ġj', 'ama', 'Ġp', 'oy', 'ais', 'ĠÃ', '±', 'e', ',', 'Ġmay', 'k'] ...`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

**Kimi K2.6** — 48 tokens, round-trip ✅
- ids: `[45015, 336, 8647, 15655, 2052, 84, 275, 13, 326, 14305, 13740, 72, 718, 675, 12927, 13, 575, 17443, 82, 15883, 336, 91865, 84, 2189, 143682, 2052, 84, 35846, 385, 712, 6236, 286, 1511, 11181, 3648, 109, 68, 11, 1545, 74] ...`
- tokens: `['Ts', 'am', 'ja', 'Ġwa', 'Ġmin', 'u', 'Ġc', '.', 'Ġn', 'wa', 'Ã±', 'i', 'Ġk', 'ast', 'ye', '.', 'ĠN', 'Ã¸', 's', 'Ġts', 'am', 'jay', 'u', 'Ġway', 'Ġmuj', 'Ġmin', 'u', 'Ġmos', 'ay', 'Ġj', 'ama', 'Ġp', 'oy', 'ais', 'ĠÃ', '±', 'e', ',', 'Ġmay', 'k'] ...`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

**NLLB-200** — 36 tokens, round-trip ❌
- ids: `[9754, 34, 197, 200, 25702, 29, 248075, 18679, 34670, 55774, 187, 248075, 84, 70158, 151212, 248086, 42648, 4157, 45108, 25702, 3077, 88, 14288, 390, 115, 21, 33027, 248079, 1783, 14912, 65379, 1393, 3031, 719, 200, 284]`
- tokens: `['▁Ts', 'am', 'ja', '▁wa', '▁minu', '▁c', '.', '▁nwa', 'ñi', '▁kast', 'ye', '.', '▁N', 'øs', '▁tsam', 'j', 'ayu', '▁way', '▁muj', '▁minu', '▁mos', 'ay', '▁jama', '▁po', 'ya', 'is', '▁ñe', ',', '▁may', 'kay', '▁nant', 'su', 'oj', 'mo', '▁wa', '...']`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

**ByT5 (pure byte-level)** — 106 tokens, round-trip ✅
- ids: `[87, 118, 100, 112, 109, 100, 35, 122, 100, 35, 112, 108, 113, 120, 35, 102, 49, 35, 113, 122, 100, 198, 180, 108, 35, 110, 100, 118, 119, 124, 104, 49, 35, 81, 198, 187, 118, 35, 119, 118] ...`
- tokens: `['T', 's', 'a', 'm', 'j', 'a', ' ', 'w', 'a', ' ', 'm', 'i', 'n', 'u', ' ', 'c', '.', ' ', 'n', 'w', 'a', 'Ã', '±', 'i', ' ', 'k', 'a', 's', 't', 'y', 'e', '.', ' ', 'N', 'Ã', '¸', 's', ' ', 't', 's'] ...`
- decoded: `Tsamja wa minu c. nwañi kastye. Nøs tsamjayu way muj minu mosay jama poyais ñe, maykay nantsuojmo wa…`

---
### zoq — Zoque, Tabasco

**Source text (first 100 chars):**
> IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …

**Tachiwin (ours)** — 36 tokens, round-trip ✅
- ids: `[4232, 63492, 1039, 11212, 4231, 356, 4026, 649, 9042, 13473, 370, 41793, 39257, 4990, 2960, 1121, 1129, 16112, 568, 3170, 873, 560, 1656, 1359, 646, 548, 719, 20770, 975, 660, 2020, 1129, 5986, 8541, 7162, 1506]`
- tokens: `['IV', '.ĠMak', 'aĠÃ±', 'Ã¸y', 'inh', 'k', 'nk', 'ot', 'yaâĢĻ', 'eĠtz', 'y', 'ambas', 'eĠteâĢĻ', 'sen', 'ado,Ġ', 'te', 'âĢĺ', 'coron', 'el', 'esĠyĠ', 'ey', 'ar', 'amb', 'oĠk', 'os', 'iĠ', 'ij', 'tyaj', 'ub', 'Ã¸', 'Ġte', 'âĢĺ', 'ejer', 'cit', 'o,ĠyĠ', 'âĢ¦']`
- decoded: `IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …`

**GPT-2** — 55 tokens, round-trip ✅
- ids: `[3824, 13, 337, 8130, 6184, 109, 24172, 88, 259, 71, 15418, 74, 313, 3972, 447, 247, 68, 256, 7357, 4131, 589, 573, 447, 247, 6248, 4533, 11, 573, 447, 246, 10215, 26261, 274, 331, 1926, 283, 22651, 479, 21707, 1312] ...`
- tokens: `['IV', '.', 'ĠM', 'aka', 'ĠÃ', '±', 'Ã¸', 'y', 'in', 'h', 'kn', 'k', 'ot', 'ya', 'âĢ', 'Ļ', 'e', 'Ġt', 'zy', 'amb', 'ase', 'Ġte', 'âĢ', 'Ļ', 'sen', 'ado', ',', 'Ġte', 'âĢ', 'ĺ', 'cor', 'onel', 'es', 'Ġy', 'Ġey', 'ar', 'ambo', 'Ġk', 'osi', 'Ġi'] ...`
- decoded: `IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 46 tokens, round-trip ✅
- ids: `[3166, 13, 386, 13637, 1717, 109, 51348, 21538, 19639, 74, 354, 7911, 67870, 259, 4341, 3042, 521, 1028, 753, 268, 2172, 11, 1028, 14336, 6133, 606, 645, 379, 3999, 640, 754, 597, 31824, 72961, 1919, 1662, 392, 6282, 1028, 14336] ...`
- tokens: `['IV', '.', ' M', 'aka', ' �', '�', 'øy', 'inh', 'kn', 'k', 'ot', 'ya', '’e', ' t', 'zy', 'amb', 'ase', ' te', '’s', 'en', 'ado', ',', ' te', '‘', 'cor', 'one', 'les', ' y', ' ey', 'aram', 'bo', ' k', 'osi', ' ij', 'ty', 'aj', 'ub', 'ø', ' te', '‘'] ...`
- decoded: `IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …`

**GPT-4o / GPT-5.x (o200k_base)** — 43 tokens, round-trip ✅
- ids: `[4478, 13, 126009, 47973, 26770, 12924, 5068, 74443, 2090, 17778, 260, 3705, 1855, 618, 729, 802, 262, 1064, 11, 729, 4676, 11111, 263, 8904, 342, 17600, 12641, 1692, 372, 12409, 38172, 1206, 1255, 431, 925, 729, 4676, 11497, 2831, 2955] ...`
- tokens: `['IV', '.', ' Maka', ' ñ', 'øy', 'inh', 'kn', 'kot', 'ya', '’e', ' t', 'zy', 'amb', 'ase', ' te', '’s', 'en', 'ado', ',', ' te', '‘', 'cor', 'on', 'eles', ' y', ' ey', 'aram', 'bo', ' k', 'osi', ' ij', 'ty', 'aj', 'ub', 'ø', ' te', '‘', 'ej', 'erc', 'ito'] ...`
- decoded: `IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …`

**Gemma 4** — 44 tokens, round-trip ✅
- ids: `[3767, 236761, 141739, 131079, 90097, 9022, 4312, 28660, 2373, 236858, 236744, 494, 2946, 1525, 781, 926, 236858, 7561, 1438, 236764, 926, 237095, 4685, 498, 7220, 570, 16724, 516, 41786, 620, 16324, 99159, 1363, 1196, 709, 237465, 926, 237095, 16308, 2447] ...`
- tokens: `['IV', '.', '▁Maka', '▁ñ', 'øy', 'inh', 'kn', 'kot', 'ya', '’', 'e', '▁t', 'zy', 'amb', 'ase', '▁te', '’', 'sen', 'ado', ',', '▁te', '‘', 'cor', 'on', 'eles', '▁y', '▁ey', 'ar', 'ambo', '▁k', 'osi', '▁ij', 'ty', 'aj', 'ub', 'ø', '▁te', '‘', 'ej', 'erc'] ...`
- decoded: `IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …`

**Meta Muse Glimmer** — 42 tokens, round-trip ✅
- ids: `[4162, 26, 154404, 131440, 87627, 4727, 4501, 68986, 3780, 18094, 260, 1962, 1859, 635, 787, 1082, 263, 1055, 24, 787, 8595, 6142, 261, 9206, 386, 36834, 15392, 984, 383, 13161, 43441, 1178, 993, 428, 3853, 787, 8595, 11254, 196043, 24] ...`
- tokens: `['IV', '.', 'ĠMaka', 'ĠÃ±', 'Ã¸y', 'inh', 'kn', 'kot', 'ya', 'âĢĻe', 'Ġt', 'zy', 'amb', 'ase', 'Ġte', 'âĢĻs', 'en', 'ado', ',', 'Ġte', 'âĢĺ', 'cor', 'on', 'eles', 'Ġy', 'Ġey', 'aram', 'bo', 'Ġk', 'osi', 'Ġij', 'ty', 'aj', 'ub', 'Ã¸', 'Ġte', 'âĢĺ', 'ej', 'ercito', ','] ...`
- decoded: `IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …`

**Mistral Large 3** — 37 tokens, round-trip ❌
- ids: `[6217, 4700, 10100, 1241, 1248, 1121, 10022, 6754, 60250, 4263, 1304, 3520, 2589, 1288, 1304, 13867, 2039, 1044, 1400, 13843, 1263, 7932, 1121, 3566, 1277, 2589, 1662, 13263, 2043, 2760, 2146, 1523, 1248, 1400, 9472, 67506, 15277]`
- tokens: `['IV', '.M', 'aka', 'ñ', 'ø', 'y', 'inh', 'kn', 'kot', 'ya', 'et', 'zy', 'amb', 'as', 'et', 'esen', 'ado', ',', 'te', 'cor', 'on', 'eles', 'y', 'ey', 'ar', 'amb', 'ok', 'osi', 'ij', 'ty', 'aj', 'ub', 'ø', 'te', 'ej', 'ercito', ',y']`
- decoded: `IV.Makañøyinhknkotyaetzyambasetesenado,tecoronelesyeyarambokosiijtyajubøteejercito,y`

**Qwen3.8** — 44 tokens, round-trip ✅
- ids: `[2990, 13, 178143, 1624, 109, 48561, 20231, 18520, 157321, 7509, 64515, 259, 4107, 2874, 507, 979, 725, 268, 2055, 11, 979, 13607, 5816, 588, 624, 374, 3781, 619, 726, 580, 29721, 69419, 1816, 1573, 386, 5958, 979, 13607, 34295, 2867] ...`
- tokens: `['IV', '.', 'ĠMaka', 'ĠÃ', '±', 'Ã¸y', 'inh', 'kn', 'kot', 'ya', 'âĢĻe', 'Ġt', 'zy', 'amb', 'ase', 'Ġte', 'âĢĻs', 'en', 'ado', ',', 'Ġte', 'âĢĺ', 'cor', 'one', 'les', 'Ġy', 'Ġey', 'aram', 'bo', 'Ġk', 'osi', 'Ġij', 'ty', 'aj', 'ub', 'Ã¸', 'Ġte', 'âĢĺ', 'ej', 'erc'] ...`
- decoded: `IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …`

**DeepSeek-V4-Flash** — 45 tokens, round-trip ✅
- ids: `[5315, 16, 373, 10118, 110007, 58285, 14593, 22333, 78642, 4789, 442, 71, 259, 3616, 2668, 726, 823, 442, 9750, 2807, 14, 823, 3505, 12896, 265, 9900, 383, 3501, 287, 79351, 473, 21339, 68588, 1189, 1587, 604, 6308, 823, 3505, 21946] ...`
- tokens: `['IV', '.', 'ĠM', 'aka', 'ĠÃ±', 'Ã¸y', 'inh', 'kn', 'kot', 'ya', 'âĢĻ', 'e', 'Ġt', 'zy', 'amb', 'ase', 'Ġte', 'âĢĻ', 'sen', 'ado', ',', 'Ġte', 'âĢĺ', 'cor', 'on', 'eles', 'Ġy', 'Ġey', 'ar', 'ambo', 'Ġk', 'osi', 'Ġij', 'ty', 'aj', 'ub', 'Ã¸', 'Ġte', 'âĢĺ', 'ej'] ...`
- decoded: `IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …`

**GLM-5.2** — 45 tokens, round-trip ✅
- ids: `[3090, 13, 386, 13326, 1683, 109, 49926, 20822, 19060, 145116, 7755, 66284, 259, 4246, 2969, 519, 1013, 748, 268, 2123, 11, 1013, 14000, 6005, 603, 642, 379, 3912, 637, 749, 595, 30603, 71312, 1881, 1630, 392, 6151, 1013, 14000, 35292] ...`
- tokens: `['IV', '.', 'ĠM', 'aka', 'ĠÃ', '±', 'Ã¸y', 'inh', 'kn', 'kot', 'ya', 'âĢĻe', 'Ġt', 'zy', 'amb', 'ase', 'Ġte', 'âĢĻs', 'en', 'ado', ',', 'Ġte', 'âĢĺ', 'cor', 'one', 'les', 'Ġy', 'Ġey', 'aram', 'bo', 'Ġk', 'osi', 'Ġij', 'ty', 'aj', 'ub', 'Ã¸', 'Ġte', 'âĢĺ', 'ej'] ...`
- decoded: `IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …`

**Kimi K2.6** — 47 tokens, round-trip ✅
- ids: `[9590, 13, 456, 16528, 3648, 109, 17443, 88, 46260, 32295, 126971, 8903, 553, 68, 258, 9506, 5148, 689, 1294, 824, 271, 5695, 11, 1294, 17272, 15042, 787, 1144, 364, 5915, 998, 6917, 718, 44966, 84756, 1276, 2835, 514, 17443, 1294] ...`
- tokens: `['IV', '.', 'ĠM', 'aka', 'ĠÃ', '±', 'Ã¸', 'y', 'inh', 'kn', 'kot', 'ya', 'âĢĻ', 'e', 'Ġt', 'zy', 'amb', 'ase', 'Ġte', 'âĢĻs', 'en', 'ado', ',', 'Ġte', 'âĢĺ', 'cor', 'one', 'les', 'Ġy', 'Ġey', 'aram', 'bo', 'Ġk', 'osi', 'Ġij', 'ty', 'aj', 'ub', 'Ã¸', 'Ġte'] ...`
- decoded: `IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …`

**NLLB-200** — 44 tokens, round-trip ❌
- ids: `[20424, 248075, 24803, 2407, 248453, 3124, 248074, 10959, 23054, 115, 3, 248061, 7, 1328, 711, 1089, 172, 3, 1558, 1080, 248079, 172, 3, 29461, 18, 12881, 35, 23, 2789, 2309, 67899, 30, 5718, 115, 109198, 248453, 172, 3, 248061, 2689] ...`
- tokens: `['▁IV', '.', '▁Maka', '▁ñ', 'ø', 'yin', 'h', 'kn', 'kot', 'ya', '<unk>', 'e', '▁t', 'zy', 'amb', 'ase', '▁te', '<unk>', 'sen', 'ado', ',', '▁te', '<unk>', 'cor', 'on', 'eles', '▁y', '▁e', 'yar', 'ambo', '▁kosi', '▁i', 'jt', 'ya', 'jub', 'ø', '▁te', '<unk>', 'e', 'jer'] ...`
- decoded: `IV. Maka ñøyinhknkotya<unk>e tzyambase te<unk>senado, te<unk>coroneles y eyarambo kosi ijtyajubø te<…`

**ByT5 (pure byte-level)** — 114 tokens, round-trip ✅
- ids: `[76, 89, 49, 35, 80, 100, 110, 100, 35, 198, 180, 198, 187, 124, 108, 113, 107, 110, 113, 110, 114, 119, 124, 100, 229, 131, 156, 104, 35, 119, 125, 124, 100, 112, 101, 100, 118, 104, 35, 119] ...`
- tokens: `['I', 'V', '.', ' ', 'M', 'a', 'k', 'a', ' ', 'Ã', '±', 'Ã', '¸', 'y', 'i', 'n', 'h', 'k', 'n', 'k', 'o', 't', 'y', 'a', 'â', '\x80', '\x99', 'e', ' ', 't', 'z', 'y', 'a', 'm', 'b', 'a', 's', 'e', ' ', 't'] ...`
- decoded: `IV. Maka ñøyinhknkotya’e tzyambase te’senado, te‘coroneles y eyarambo kosi ijtyajubø te‘ejercito, y …`

---
### zor — Otetzame

**Source text (first 100 chars):**
> Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…

**Tachiwin (ours)** — 39 tokens, round-trip ✅
- ids: `[333, 1705, 620, 8605, 752, 1392, 2593, 1238, 11067, 924, 11245, 719, 20770, 25712, 578, 571, 1656, 1238, 639, 1276, 307, 800, 11688, 25559, 776, 63123, 1195, 5691, 776, 2633, 365, 63123, 5691, 1202, 1094, 370, 10889, 22371, 1506]`
- tokens: `['T', 'eĠch', "a'", 'maĠt', 'su', 'jt', 'sib', 'Ã²', 'de,Ġ', 'teĠ', 'omoĠ', 'ij', 'tyaj', 'uĠsu', 'Ã±', 'it', 'amb', 'Ã²', 'Ġk', 'uy', ':', 'Ġts', 'it,Ġ', 'akuy', ',Ġt', 'Ã²j', 'sh', 'kuy', ',Ġt', 'ajk', 't', 'Ã²j', 'kuy', ',Ġk', 'ama', 'y', ';Ġy', 'ĠtsaâĢĻ', 'âĢ¦']`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…`

**GPT-2** — 63 tokens, round-trip ✅
- ids: `[6767, 17792, 1101, 64, 256, 2385, 73, 912, 571, 127, 110, 2934, 11, 573, 267, 5908, 1312, 73, 774, 1228, 84, 424, 12654, 270, 4131, 127, 110, 479, 4669, 25, 40379, 270, 11, 47594, 4669, 11, 256, 127, 110, 73] ...`
- tokens: `['Te', 'Ġcha', "'m", 'a', 'Ġt', 'su', 'j', 'ts', 'ib', 'Ã', '²', 'de', ',', 'Ġte', 'Ġo', 'mo', 'Ġi', 'j', 'ty', 'aj', 'u', 'Ġsu', 'Ã±', 'it', 'amb', 'Ã', '²', 'Ġk', 'uy', ':', 'Ġts', 'it', ',', 'Ġak', 'uy', ',', 'Ġt', 'Ã', '²', 'j'] ...`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 53 tokens, round-trip ✅
- ids: `[6777, 13826, 2846, 64, 10814, 9832, 2641, 581, 22980, 451, 11, 1028, 297, 6489, 72961, 1919, 52513, 924, 5771, 275, 3042, 22980, 597, 4168, 25, 10814, 275, 11, 17774, 4168, 11, 259, 22980, 73, 939, 74, 4168, 11, 259, 1662] ...`
- tokens: `['Te', ' cha', "'m", 'a', ' ts', 'uj', 'ts', 'ib', 'ò', 'de', ',', ' te', ' o', 'mo', ' ij', 'ty', 'aju', ' su', 'ñ', 'it', 'amb', 'ò', ' k', 'uy', ':', ' ts', 'it', ',', ' ak', 'uy', ',', ' t', 'ò', 'j', 'sh', 'k', 'uy', ',', ' t', 'aj'] ...`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…`

**GPT-4o / GPT-5.x (o200k_base)** — 47 tokens, round-trip ✅
- ids: `[6352, 7884, 11146, 64, 6601, 5848, 1561, 526, 3088, 613, 11, 729, 157903, 38172, 1206, 15350, 593, 1871, 278, 1855, 3088, 51740, 25, 6601, 278, 11, 2946, 3731, 11, 147140, 73, 1116, 74, 3731, 11, 44731, 2157, 3088, 88082, 3731] ...`
- tokens: `['Te', ' cha', "'m", 'a', ' ts', 'uj', 'ts', 'ib', 'ò', 'de', ',', ' te', ' omo', ' ij', 'ty', 'aju', ' su', 'ñ', 'it', 'amb', 'ò', ' kuy', ':', ' ts', 'it', ',', ' ak', 'uy', ',', ' tò', 'j', 'sh', 'k', 'uy', ',', ' taj', 'kt', 'ò', 'jk', 'uy'] ...`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…`

**Gemma 4** — 51 tokens, round-trip ✅
- ids: `[5548, 8700, 236789, 841, 494, 2914, 236804, 1412, 748, 237493, 893, 236764, 926, 512, 1289, 99159, 1363, 16660, 664, 237168, 509, 1525, 237493, 163186, 236787, 24696, 509, 236764, 8025, 2564, 236764, 494, 237493, 236804, 1179, 236767, 2564, 236764, 53504, 2467] ...`
- tokens: `['Te', '▁cha', "'", 'ma', '▁t', 'su', 'j', 'ts', 'ib', 'ò', 'de', ',', '▁te', '▁o', 'mo', '▁ij', 'ty', 'aju', '▁su', 'ñ', 'it', 'amb', 'ò', '▁kuy', ':', '▁ts', 'it', ',', '▁ak', 'uy', ',', '▁t', 'ò', 'j', 'sh', 'k', 'uy', ',', '▁taj', 'kt'] ...`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…`

**Meta Muse Glimmer** — 48 tokens, round-trip ✅
- ids: `[6429, 11192, 17528, 77, 15588, 2987, 1420, 609, 3156, 454, 24, 787, 3390, 91, 43441, 1178, 20588, 819, 2261, 283, 1859, 3156, 128263, 38, 15588, 283, 24, 6119, 1931, 24, 260, 3156, 86, 164005, 1931, 24, 48730, 1725, 3156, 56949] ...`
- tokens: `['Te', 'Ġcha', "'m", 'a', 'Ġts', 'uj', 'ts', 'ib', 'Ã²', 'de', ',', 'Ġte', 'Ġom', 'o', 'Ġij', 'ty', 'aju', 'Ġsu', 'Ã±', 'it', 'amb', 'Ã²', 'Ġkuy', ':', 'Ġts', 'it', ',', 'Ġak', 'uy', ',', 'Ġt', 'Ã²', 'j', 'shk', 'uy', ',', 'Ġtaj', 'kt', 'Ã²', 'jk'] ...`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…`

**Mistral Large 3** — 48 tokens, round-trip ❌
- ids: `[9510, 4202, 4525, 2476, 7657, 2392, 1612, 1242, 1558, 1044, 1400, 13632, 2043, 2760, 2146, 30226, 1241, 1276, 2589, 1242, 4106, 1121, 1058, 2392, 1276, 1044, 1489, 5739, 26201, 1242, 1106, 2958, 4106, 1121, 1044, 90401, 2887, 1242, 1106, 4106] ...`
- tokens: `['Te', 'cha', "'m", 'ats', 'uj', 'ts', 'ib', 'ò', 'de', ',', 'te', 'omo', 'ij', 'ty', 'aj', 'usu', 'ñ', 'it', 'amb', 'ò', 'ku', 'y', ':', 'ts', 'it', ',', 'ak', 'uy', ',t', 'ò', 'j', 'sh', 'ku', 'y', ',', 'taj', 'kt', 'ò', 'j', 'ku'] ...`
- decoded: `Techa'matsujtsibòde,teomoijtyajusuñitambòkuy:tsit,akuy,tòjshkuy,tajktòjkuy,kamay;ytsa`

**Qwen3.8** — 51 tokens, round-trip ✅
- ids: `[6430, 13127, 2688, 64, 10277, 9348, 2491, 564, 21502, 442, 11, 979, 296, 6154, 69419, 1816, 49683, 885, 5476, 275, 2874, 21502, 580, 3940, 25, 10277, 275, 11, 16814, 3940, 11, 223994, 73, 898, 74, 3940, 11, 156639, 5659, 21502] ...`
- tokens: `['Te', 'Ġcha', "'m", 'a', 'Ġts', 'uj', 'ts', 'ib', 'Ã²', 'de', ',', 'Ġte', 'Ġo', 'mo', 'Ġij', 'ty', 'aju', 'Ġsu', 'Ã±', 'it', 'amb', 'Ã²', 'Ġk', 'uy', ':', 'Ġts', 'it', ',', 'Ġak', 'uy', ',', 'ĠtÃ²', 'j', 'sh', 'k', 'uy', ',', 'Ġtaj', 'kt', 'Ã²'] ...`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…`

**DeepSeek-V4-Flash** — 53 tokens, round-trip ✅
- ids: `[9123, 15782, 9, 2258, 30060, 4421, 1648, 686, 8644, 928, 14, 823, 6320, 81, 68588, 1189, 47837, 498, 5119, 279, 2668, 8644, 473, 6843, 28, 30060, 279, 14, 108854, 91, 14, 259, 8644, 76, 3037, 6648, 91, 14, 95045, 3691] ...`
- tokens: `['Te', 'Ġcha', "'", 'ma', 'Ġts', 'uj', 'ts', 'ib', 'Ã²', 'de', ',', 'Ġte', 'Ġom', 'o', 'Ġij', 'ty', 'aju', 'Ġsu', 'Ã±', 'it', 'amb', 'Ã²', 'Ġk', 'uy', ':', 'Ġts', 'it', ',', 'Ġaku', 'y', ',', 'Ġt', 'Ã²', 'j', 'sh', 'ku', 'y', ',', 'Ġtaj', 'kt'] ...`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…`

**GLM-5.2** — 52 tokens, round-trip ✅
- ids: `[6639, 13508, 2776, 64, 10586, 9631, 2576, 579, 22135, 450, 11, 1013, 297, 6355, 71312, 1881, 51075, 913, 5653, 275, 2969, 22135, 595, 4076, 25, 10586, 275, 11, 17303, 4076, 11, 259, 22135, 73, 927, 74, 4076, 11, 147836, 5840] ...`
- tokens: `['Te', 'Ġcha', "'m", 'a', 'Ġts', 'uj', 'ts', 'ib', 'Ã²', 'de', ',', 'Ġte', 'Ġo', 'mo', 'Ġij', 'ty', 'aju', 'Ġsu', 'Ã±', 'it', 'amb', 'Ã²', 'Ġk', 'uy', ':', 'Ġts', 'it', ',', 'Ġak', 'uy', ',', 'Ġt', 'Ã²', 'j', 'sh', 'k', 'uy', ',', 'Ġtaj', 'kt'] ...`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…`

**Kimi K2.6** — 53 tokens, round-trip ✅
- ids: `[11273, 28833, 14404, 64, 15883, 13453, 1891, 782, 19306, 565, 11, 1294, 298, 13682, 84756, 1276, 73171, 1054, 13740, 277, 5148, 19306, 718, 8130, 25, 15883, 277, 11, 26814, 8130, 11, 258, 19306, 73, 1437, 74, 8130, 11, 258, 2835] ...`
- tokens: `['Te', 'Ġcha', "'m", 'a', 'Ġts', 'uj', 'ts', 'ib', 'Ã²', 'de', ',', 'Ġte', 'Ġo', 'mo', 'Ġij', 'ty', 'aju', 'Ġsu', 'Ã±', 'it', 'amb', 'Ã²', 'Ġk', 'uy', ':', 'Ġts', 'it', ',', 'Ġak', 'uy', ',', 'Ġt', 'Ã²', 'j', 'sh', 'k', 'uy', ',', 'Ġt', 'aj'] ...`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…`

**NLLB-200** — 45 tokens, round-trip ❌
- ids: `[2048, 1774, 248116, 184, 863, 2343, 248065, 41343, 214463, 248079, 172, 14692, 30, 5718, 115, 488, 327, 248428, 36, 711, 248377, 8470, 248144, 78979, 248079, 1768, 248078, 248079, 23552, 248086, 526, 215058, 248079, 15498, 4553, 248377, 248086, 215058, 248079, 72833] ...`
- tokens: `['▁Te', '▁cha', "'", 'ma', '▁ts', 'uj', 't', 'sib', 'òde', ',', '▁te', '▁omo', '▁i', 'jt', 'ya', 'ju', '▁su', 'ñ', 'it', 'amb', 'ò', '▁kuy', ':', '▁tsit', ',', '▁aku', 'y', ',', '▁tò', 'j', 'sh', 'kuy', ',', '▁taj', 'kt', 'ò', 'j', 'kuy', ',', '▁kamay'] ...`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa<…`

**ByT5 (pure byte-level)** — 110 tokens, round-trip ✅
- ids: `[87, 104, 35, 102, 107, 100, 42, 112, 100, 35, 119, 118, 120, 109, 119, 118, 108, 101, 198, 181, 103, 104, 47, 35, 119, 104, 35, 114, 112, 114, 35, 108, 109, 119, 124, 100, 109, 120, 35, 118] ...`
- tokens: `['T', 'e', ' ', 'c', 'h', 'a', "'", 'm', 'a', ' ', 't', 's', 'u', 'j', 't', 's', 'i', 'b', 'Ã', '²', 'd', 'e', ',', ' ', 't', 'e', ' ', 'o', 'm', 'o', ' ', 'i', 'j', 't', 'y', 'a', 'j', 'u', ' ', 's'] ...`
- decoded: `Te cha'ma tsujtsibòde, te omo ijtyaju suñitambò kuy: tsit, akuy, tòjshkuy, tajktòjkuy, kamay; y tsa’…`

---
### zos — Otetzame

**Source text (first 100 chars):**
> PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …

**Tachiwin (ours)** — 44 tokens, round-trip ✅
- ids: `[8098, 324, 1577, 339, 2433, 1669, 2433, 30440, 1022, 716, 5349, 353, 7239, 15685, 2260, 620, 6409, 917, 2273, 549, 899, 1211, 679, 5887, 555, 596, 812, 322, 1392, 583, 1642, 15385, 5349, 353, 7239, 1252, 5189, 679, 2311, 620] ...`
- tokens: `['PE', 'K', 'AT', 'Z', 'AM', 'ER', 'AM', 'Ġ64', 'ĠT', 'um', 'Ã¤Ġn', 'h', "ka'", 'eĠyĠ', 'ky', "a'", 'eĠ(', 'uj', 'sy', 'an', 'ht', 'amp', 'Ã¤', 'Ġjay', 'er', 'am', ')Ġ', 'I', 'jt', 'un', 'hn', 'aĠtum', 'Ã¤Ġn', 'h', "ka'", 'eĠy', 'Ġtum', 'Ã¤', 'Ġky', "a'"] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

**GPT-2** — 56 tokens, round-trip ✅
- ids: `[11401, 42, 1404, 57, 2390, 1137, 2390, 5598, 309, 388, 11033, 299, 71, 4914, 6, 68, 331, 479, 3972, 6, 68, 357, 23577, 1837, 272, 4352, 696, 11033, 474, 2794, 321, 8, 314, 73, 28286, 71, 2616, 11814, 11033, 299] ...`
- tokens: `['PE', 'K', 'AT', 'Z', 'AM', 'ER', 'AM', 'Ġ64', 'ĠT', 'um', 'Ã¤', 'Ġn', 'h', 'ka', "'", 'e', 'Ġy', 'Ġk', 'ya', "'", 'e', 'Ġ(', 'uj', 'sy', 'an', 'ht', 'amp', 'Ã¤', 'Ġj', 'ayer', 'am', ')', 'ĠI', 'j', 'tun', 'h', 'na', 'Ġtum', 'Ã¤', 'Ġn'] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

**GPT-3.5 / GPT-4 (cl100k_base)** — 51 tokens, round-trip ✅
- ids: `[1777, 42, 835, 57, 1428, 643, 1428, 220, 1227, 350, 372, 2357, 20921, 4657, 48968, 379, 597, 7911, 48968, 320, 84, 2580, 8503, 427, 1141, 2357, 503, 1155, 309, 8, 358, 58305, 359, 71, 3458, 15756, 2357, 20921, 4657, 48968] ...`
- tokens: `['PE', 'K', 'AT', 'Z', 'AM', 'ER', 'AM', ' ', '64', ' T', 'um', 'ä', ' nh', 'ka', "'e", ' y', ' k', 'ya', "'e", ' (', 'u', 'js', 'yan', 'ht', 'amp', 'ä', ' j', 'ayer', 'am', ')', ' I', 'jt', 'un', 'h', 'na', ' tum', 'ä', ' nh', 'ka', "'e"] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

**GPT-4o / GPT-5.x (o200k_base)** — 47 tokens, round-trip ✅
- ids: `[3111, 42, 1228, 57, 2148, 866, 2148, 220, 2220, 57110, 450, 5467, 1854, 17920, 342, 125268, 17920, 350, 84, 4203, 10134, 470, 1515, 450, 441, 1630, 313, 8, 357, 34444, 373, 131420, 14803, 450, 5467, 1854, 17920, 342, 14803, 450] ...`
- tokens: `['PE', 'K', 'AT', 'Z', 'AM', 'ER', 'AM', ' ', '64', ' Tum', 'ä', ' nh', 'ka', "'e", ' y', ' kya', "'e", ' (', 'u', 'js', 'yan', 'ht', 'amp', 'ä', ' j', 'ayer', 'am', ')', ' I', 'jt', 'un', 'hna', ' tum', 'ä', ' nh', 'ka', "'e", ' y', ' tum', 'ä'] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

**Gemma 4** — 51 tokens, round-trip ✅
- ids: `[4110, 147739, 236953, 1936, 1089, 1936, 236743, 236825, 236812, 38164, 236970, 2831, 2339, 236789, 236744, 570, 45862, 236789, 236744, 568, 236756, 2092, 8669, 613, 1414, 236970, 673, 2435, 546, 236768, 564, 35300, 602, 108745, 8663, 236970, 2831, 2339, 236789, 236744] ...`
- tokens: `['PE', 'KAT', 'Z', 'AM', 'ER', 'AM', '▁', '6', '4', '▁Tum', 'ä', '▁nh', 'ka', "'", 'e', '▁y', '▁kya', "'", 'e', '▁(', 'u', 'js', 'yan', 'ht', 'amp', 'ä', '▁j', 'ayer', 'am', ')', '▁I', 'jt', 'un', 'hna', '▁tum', 'ä', '▁nh', 'ka', "'", 'e'] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

**Meta Muse Glimmer** — 49 tokens, round-trip ✅
- ids: `[3279, 175693, 70, 1964, 852, 1964, 220, 1915, 54323, 688, 1326, 1817, 19945, 386, 383, 3780, 19945, 330, 2987, 95, 10637, 467, 1594, 688, 493, 2095, 316, 21, 372, 19791, 309, 84, 1499, 15275, 688, 1326, 1817, 19945, 386, 15275] ...`
- tokens: `['PE', 'KAT', 'Z', 'AM', 'ER', 'AM', 'Ġ', '64', 'ĠTum', 'Ã¤', 'Ġnh', 'ka', "'e", 'Ġy', 'Ġk', 'ya', "'e", 'Ġ(', 'uj', 's', 'yan', 'ht', 'amp', 'Ã¤', 'Ġj', 'ayer', 'am', ')', 'ĠI', 'jt', 'un', 'h', 'na', 'Ġtum', 'Ã¤', 'Ġnh', 'ka', "'e", 'Ġy', 'Ġtum'] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

**Mistral Large 3** — 48 tokens, round-trip ❌
- ids: `[7134, 1075, 3313, 1090, 6758, 2794, 6758, 1054, 1052, 1084, 1403, 1228, 3556, 3002, 1039, 3566, 1107, 4263, 11424, 24952, 6519, 10978, 1478, 2372, 1228, 1106, 2950, 1325, 1041, 1073, 26082, 1384, 7014, 24384, 1228, 3556, 3002, 11424, 3446, 1403] ...`
- tokens: `['PE', 'K', 'AT', 'Z', 'AM', 'ER', 'AM', '6', '4', 'T', 'um', 'ä', 'nh', 'ka', "'", 'ey', 'k', 'ya', "'e", '(u', 'js', 'yan', 'ht', 'amp', 'ä', 'j', 'ayer', 'am', ')', 'I', 'jt', 'un', 'hn', 'atum', 'ä', 'nh', 'ka', "'e", 'yt', 'um'] ...`
- decoded: `PEKATZAMERAM64Tumänhka'eykya'e(ujsyanhtampäjayeram)Ijtunhnatumänhka'eytumäkya'e.Ka'uk`

**Qwen3.8** — 51 tokens, round-trip ✅
- ids: `[1679, 42, 802, 57, 1354, 622, 1354, 220, 21, 19, 181404, 2230, 19687, 4405, 46272, 374, 580, 7509, 46272, 318, 84, 2439, 8080, 418, 1085, 2230, 492, 1099, 308, 8, 353, 55290, 354, 71, 3267, 14946, 2230, 19687, 4405, 46272] ...`
- tokens: `['PE', 'K', 'AT', 'Z', 'AM', 'ER', 'AM', 'Ġ', '6', '4', 'ĠTum', 'Ã¤', 'Ġnh', 'ka', "'e", 'Ġy', 'Ġk', 'ya', "'e", 'Ġ(', 'u', 'js', 'yan', 'ht', 'amp', 'Ã¤', 'Ġj', 'ayer', 'am', ')', 'ĠI', 'jt', 'un', 'h', 'na', 'Ġtum', 'Ã¤', 'Ġnh', 'ka', "'e"] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

**DeepSeek-V4-Flash** — 50 tokens, round-trip ✅
- ids: `[10644, 45, 2063, 60, 4130, 1647, 4130, 223, 2892, 57667, 1419, 23622, 3332, 67285, 383, 473, 4789, 67285, 343, 4421, 85, 12098, 491, 2030, 1419, 597, 7642, 356, 11, 342, 54000, 371, 74, 2720, 8746, 1419, 23622, 3332, 67285, 383] ...`
- tokens: `['PE', 'K', 'AT', 'Z', 'AM', 'ER', 'AM', 'Ġ', '64', 'ĠTum', 'Ã¤', 'Ġnh', 'ka', "'e", 'Ġy', 'Ġk', 'ya', "'e", 'Ġ(', 'uj', 's', 'yan', 'ht', 'amp', 'Ã¤', 'Ġj', 'ayer', 'am', ')', 'ĠI', 'jt', 'un', 'h', 'na', 'Ġtum', 'Ã¤', 'Ġnh', 'ka', "'e", 'Ġy'] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

**GLM-5.2** — 50 tokens, round-trip ✅
- ids: `[1740, 42, 828, 57, 1402, 640, 1402, 220, 102636, 350, 372, 2305, 20262, 4554, 47570, 379, 595, 7755, 47570, 320, 84, 2519, 8338, 426, 1121, 2305, 502, 1135, 309, 8, 358, 56820, 359, 133873, 15382, 2305, 20262, 4554, 47570, 379] ...`
- tokens: `['PE', 'K', 'AT', 'Z', 'AM', 'ER', 'AM', 'Ġ', '64', 'ĠT', 'um', 'Ã¤', 'Ġnh', 'ka', "'e", 'Ġy', 'Ġk', 'ya', "'e", 'Ġ(', 'u', 'js', 'yan', 'ht', 'amp', 'Ã¤', 'Ġj', 'ayer', 'am', ')', 'ĠI', 'jt', 'un', 'hna', 'Ġtum', 'Ã¤', 'Ġnh', 'ka', "'e", 'Ġy'] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

**Kimi K2.6** — 50 tokens, round-trip ✅
- ids: `[2561, 42, 1192, 57, 2102, 860, 2102, 220, 1803, 79926, 4466, 55445, 6296, 94799, 364, 718, 8903, 94799, 347, 84, 4171, 15776, 495, 2139, 4466, 712, 2877, 336, 8, 374, 59425, 445, 71, 4768, 24887, 4466, 55445, 6296, 94799, 364] ...`
- tokens: `['PE', 'K', 'AT', 'Z', 'AM', 'ER', 'AM', 'Ġ', '64', 'ĠTum', 'Ã¤', 'Ġnh', 'ka', "'e", 'Ġy', 'Ġk', 'ya', "'e", 'Ġ(', 'u', 'js', 'yan', 'ht', 'amp', 'Ã¤', 'Ġj', 'ayer', 'am', ')', 'ĠI', 'jt', 'un', 'h', 'na', 'Ġtum', 'Ã¤', 'Ġnh', 'ka', "'e", 'Ġy'] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

**NLLB-200** — 49 tokens, round-trip ❌
- ids: `[121, 18317, 43, 248492, 10225, 6070, 10225, 22187, 32043, 248164, 743, 162, 248116, 248061, 35, 4601, 248116, 248061, 104, 2343, 248066, 1067, 1453, 897, 248164, 30904, 61652, 248161, 117, 5718, 24, 19232, 4443, 248164, 743, 162, 248116, 248061, 35, 4443] ...`
- tokens: `['▁P', 'EK', 'AT', 'Z', 'AM', 'ER', 'AM', '▁64', '▁Tum', 'ä', '▁nh', 'ka', "'", 'e', '▁y', '▁kya', "'", 'e', '▁(', 'uj', 's', 'yan', 'ht', 'amp', 'ä', '▁jay', 'eram', ')', '▁I', 'jt', 'un', 'hna', '▁tum', 'ä', '▁nh', 'ka', "'", 'e', '▁y', '▁tum'] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

**ByT5 (pure byte-level)** — 107 tokens, round-trip ✅
- ids: `[83, 72, 78, 68, 87, 93, 68, 80, 72, 85, 68, 80, 35, 57, 55, 35, 87, 120, 112, 198, 167, 35, 113, 107, 110, 100, 42, 104, 35, 124, 35, 110, 124, 100, 42, 104, 35, 43, 120, 109] ...`
- tokens: `['P', 'E', 'K', 'A', 'T', 'Z', 'A', 'M', 'E', 'R', 'A', 'M', ' ', '6', '4', ' ', 'T', 'u', 'm', 'Ã', '¤', ' ', 'n', 'h', 'k', 'a', "'", 'e', ' ', 'y', ' ', 'k', 'y', 'a', "'", 'e', ' ', '(', 'u', 'j'] ...`
- decoded: `PEKATZAMERAM 64 Tumä nhka'e y kya'e (ujsyanhtampä jayeram) Ijtunhna tumä nhka'e y tumä kya'e. Ka'uk …`

---
### zoh — Tzunitzame

**Source text (first 100 chars):**
> Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…

**Tachiwin (ours)** — 36 tokens, round-trip ✅
- ids: `[43835, 36322, 5887, 7388, 1252, 2340, 882, 1538, 642, 3086, 2081, 24505, 581, 1441, 616, 8144, 4896, 35185, 4779, 16303, 1276, 660, 1441, 49580, 38659, 1012, 1099, 4896, 1700, 2084, 55371, 33830, 2081, 575, 908, 1506]`
- tokens: `['Tum', 'Ġchik', 'Ġjay', 'âĢĻun', 'eĠy', 'akĠ', 'ang', 'ki', 'mo', 'yÃ¸', 'Ġbi', 'yĠma', 'ma', ',Ġy', 'ak', 'Ã¸Ġn', 'Ã¸k', 'oĠi', 'yĠx', 'ixĠj', 'uy', 'Ã¸', ',Ġy', 'Ã¸ts', 'Ã¸Ġb', 'iĠm', 'ats', 'Ã¸k', 'paĠ', 'anj', 'i,Ġts', 'Ã¸kÃ¸', 'Ġbi', 'yĠ', 'xi', 'âĢ¦']`
- decoded: `Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…`

**GPT-2** — 54 tokens, round-trip ✅
- ids: `[51, 388, 442, 1134, 474, 323, 447, 247, 1726, 46251, 3550, 74, 320, 726, 24172, 3182, 88, 285, 1689, 11, 46251, 24172, 299, 24172, 7204, 1312, 88, 2124, 844, 474, 4669, 24172, 11, 331, 24172, 912, 24172, 3182, 46054, 24172] ...`
- tokens: `['T', 'um', 'Ġch', 'ik', 'Ġj', 'ay', 'âĢ', 'Ļ', 'une', 'Ġyak', 'Ġang', 'k', 'im', 'oy', 'Ã¸', 'Ġbi', 'y', 'Ġm', 'ama', ',', 'Ġyak', 'Ã¸', 'Ġn', 'Ã¸', 'ko', 'Ġi', 'y', 'Ġx', 'ix', 'Ġj', 'uy', 'Ã¸', ',', 'Ġy', 'Ã¸', 'ts', 'Ã¸', 'Ġbi', 'Ġmats', 'Ã¸'] ...`
- decoded: `Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 47 tokens, round-trip ✅
- ids: `[51, 372, 523, 1609, 503, 352, 36577, 74778, 6590, 58993, 2303, 6282, 6160, 88, 57264, 11, 74778, 6282, 56005, 9509, 51514, 865, 953, 503, 4168, 6282, 11, 379, 6282, 2641, 6282, 6160, 62156, 6282, 74, 6733, 459, 7910, 11, 10814] ...`
- tokens: `['T', 'um', ' ch', 'ik', ' j', 'ay', '’une', ' yak', ' ang', 'kim', 'oy', 'ø', ' bi', 'y', ' mama', ',', ' yak', 'ø', ' nø', 'ko', ' iy', ' x', 'ix', ' j', 'uy', 'ø', ',', ' y', 'ø', 'ts', 'ø', ' bi', ' mats', 'ø', 'k', 'pa', ' an', 'ji', ',', ' ts'] ...`
- decoded: `Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…`

**GPT-4o / GPT-5.x (o200k_base)** — 40 tokens, round-trip ✅
- ids: `[150608, 104014, 187890, 11808, 16000, 2929, 26371, 1107, 925, 52854, 38869, 11, 16000, 925, 97799, 3593, 16626, 1215, 1128, 441, 3731, 925, 11, 342, 925, 1561, 925, 4424, 41930, 55980, 3899, 448, 4133, 11, 6601, 55980, 925, 52854, 26869, 1131]`
- tokens: `['Tum', ' chik', ' jay', '’une', ' yak', ' ang', 'kim', 'oy', 'ø', ' biy', ' mama', ',', ' yak', 'ø', ' nø', 'ko', ' iy', ' x', 'ix', ' j', 'uy', 'ø', ',', ' y', 'ø', 'ts', 'ø', ' bi', ' mats', 'øk', 'pa', ' an', 'ji', ',', ' ts', 'øk', 'ø', ' biy', ' xi', '…']`
- decoded: `Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…`

**Gemma 4** — 40 tokens, round-trip ✅
- ids: `[93042, 189348, 85680, 236858, 2253, 25294, 2916, 23414, 1088, 237465, 230205, 47656, 236764, 25294, 237465, 105293, 3799, 52085, 160168, 673, 2564, 237465, 236764, 570, 237465, 1412, 237465, 2702, 64263, 184136, 4423, 614, 5573, 236764, 24696, 184136, 237465, 230205, 40702, 237064]`
- tokens: `['Tum', '▁chik', '▁jay', '’', 'une', '▁yak', '▁ang', 'kim', 'oy', 'ø', '▁biy', '▁mama', ',', '▁yak', 'ø', '▁nø', 'ko', '▁iy', '▁xix', '▁j', 'uy', 'ø', ',', '▁y', 'ø', 'ts', 'ø', '▁bi', '▁mats', 'øk', 'pa', '▁an', 'ji', ',', '▁ts', 'øk', 'ø', '▁biy', '▁xi', '…']`
- decoded: `Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…`

**Meta Muse Glimmer** — 43 tokens, round-trip ✅
- ids: `[64, 369, 522, 558, 493, 409, 12534, 19243, 2630, 20778, 1468, 3853, 147190, 84154, 24, 19243, 3853, 63424, 3389, 32751, 831, 1057, 493, 1931, 3853, 24, 386, 3853, 1420, 3853, 5027, 137442, 101645, 4467, 315, 3600, 24, 15588, 101645, 3853] ...`
- tokens: `['T', 'um', 'Ġch', 'ik', 'Ġj', 'ay', 'âĢĻune', 'Ġyak', 'Ġang', 'kim', 'oy', 'Ã¸', 'Ġbiy', 'Ġmama', ',', 'Ġyak', 'Ã¸', 'ĠnÃ¸', 'ko', 'Ġiy', 'Ġx', 'ix', 'Ġj', 'uy', 'Ã¸', ',', 'Ġy', 'Ã¸', 'ts', 'Ã¸', 'Ġbi', 'Ġmats', 'Ã¸k', 'pa', 'Ġan', 'ji', ',', 'Ġts', 'Ã¸k', 'Ã¸'] ...`
- decoded: `Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…`

**Mistral Large 3** — 46 tokens, round-trip ❌
- ids: `[1084, 1403, 1331, 1552, 1106, 1417, 2471, 89828, 1533, 23125, 2340, 1248, 8283, 2360, 3490, 15277, 1489, 1248, 1110, 1248, 3505, 5077, 1120, 2111, 5517, 1121, 1248, 15277, 1248, 2392, 1248, 1098, 1329, 2476, 1248, 1107, 5142, 1271, 5297, 1044] ...`
- tokens: `['T', 'um', 'ch', 'ik', 'j', 'ay', 'une', 'yak', 'ang', 'kim', 'oy', 'ø', 'bi', 'ym', 'ama', ',y', 'ak', 'ø', 'n', 'ø', 'ko', 'iy', 'x', 'ix', 'ju', 'y', 'ø', ',y', 'ø', 'ts', 'ø', 'b', 'im', 'ats', 'ø', 'k', 'pa', 'an', 'ji', ','] ...`
- decoded: `Tumchikjayuneyakangkimoyøbiymama,yakønøkoiyxixjuyø,yøtsøbimatsøkpaanji,tsøkøbiyxi`

**Qwen3.8** — 45 tokens, round-trip ✅
- ids: `[51, 367, 509, 1524, 492, 347, 34304, 71173, 6252, 55949, 2181, 5958, 5843, 88, 54276, 11, 71173, 5958, 53059, 9048, 48717, 830, 911, 492, 3940, 5958, 11, 374, 5958, 2491, 5958, 5843, 58999, 191751, 6387, 449, 7508, 11, 10277, 191751] ...`
- tokens: `['T', 'um', 'Ġch', 'ik', 'Ġj', 'ay', 'âĢĻune', 'Ġyak', 'Ġang', 'kim', 'oy', 'Ã¸', 'Ġbi', 'y', 'Ġmama', ',', 'Ġyak', 'Ã¸', 'ĠnÃ¸', 'ko', 'Ġiy', 'Ġx', 'ix', 'Ġj', 'uy', 'Ã¸', ',', 'Ġy', 'Ã¸', 'ts', 'Ã¸', 'Ġbi', 'Ġmats', 'Ã¸k', 'pa', 'Ġan', 'ji', ',', 'Ġts', 'Ã¸k'] ...`
- decoded: `Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…`

**DeepSeek-V4-Flash** — 50 tokens, round-trip ✅
- ids: `[54, 395, 537, 635, 597, 386, 442, 2735, 84111, 3341, 40415, 1260, 6308, 3242, 91, 82431, 14, 84111, 6308, 313, 6308, 5483, 1008, 91, 1527, 1423, 597, 6843, 6308, 14, 383, 6308, 1648, 6308, 3242, 85379, 6308, 77, 6256, 411] ...`
- tokens: `['T', 'um', 'Ġch', 'ik', 'Ġj', 'ay', 'âĢĻ', 'une', 'Ġyak', 'Ġang', 'kim', 'oy', 'Ã¸', 'Ġbi', 'y', 'Ġmama', ',', 'Ġyak', 'Ã¸', 'Ġn', 'Ã¸', 'ko', 'Ġi', 'y', 'Ġx', 'ix', 'Ġj', 'uy', 'Ã¸', ',', 'Ġy', 'Ã¸', 'ts', 'Ã¸', 'Ġbi', 'Ġmats', 'Ã¸', 'k', 'pa', 'Ġan'] ...`
- decoded: `Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…`

**GLM-5.2** — 47 tokens, round-trip ✅
- ids: `[51, 372, 521, 1579, 502, 352, 35301, 73105, 6454, 57497, 2253, 6151, 6032, 88, 55785, 11, 73105, 6151, 54537, 9322, 50084, 856, 941, 502, 4076, 6151, 11, 379, 6151, 2576, 6151, 6032, 60628, 6151, 74, 6595, 458, 7754, 11, 10586] ...`
- tokens: `['T', 'um', 'Ġch', 'ik', 'Ġj', 'ay', 'âĢĻune', 'Ġyak', 'Ġang', 'kim', 'oy', 'Ã¸', 'Ġbi', 'y', 'Ġmama', ',', 'Ġyak', 'Ã¸', 'ĠnÃ¸', 'ko', 'Ġiy', 'Ġx', 'ix', 'Ġj', 'uy', 'Ã¸', ',', 'Ġy', 'Ã¸', 'ts', 'Ã¸', 'Ġbi', 'Ġmats', 'Ã¸', 'k', 'pa', 'Ġan', 'ji', ',', 'Ġts'] ...`
- decoded: `Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…`

**Kimi K2.6** — 49 tokens, round-trip ✅
- ids: `[51, 451, 650, 2046, 712, 385, 553, 4843, 160113, 5458, 65738, 1511, 17443, 291, 5769, 104540, 11, 160113, 17443, 326, 17443, 13085, 95825, 1288, 1274, 712, 8130, 17443, 11, 364, 17443, 1891, 17443, 8245, 66720, 17443, 74, 10679, 519, 15799] ...`
- tokens: `['T', 'um', 'Ġch', 'ik', 'Ġj', 'ay', 'âĢĻ', 'une', 'Ġyak', 'Ġang', 'kim', 'oy', 'Ã¸', 'Ġb', 'iy', 'Ġmama', ',', 'Ġyak', 'Ã¸', 'Ġn', 'Ã¸', 'ko', 'Ġiy', 'Ġx', 'ix', 'Ġj', 'uy', 'Ã¸', ',', 'Ġy', 'Ã¸', 'ts', 'Ã¸', 'Ġbi', 'Ġmats', 'Ã¸', 'k', 'pa', 'Ġan', 'ji'] ...`
- decoded: `Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…`

**NLLB-200** — 40 tokens, round-trip ❌
- ids: `[32043, 10451, 30904, 3, 2940, 2948, 477, 248071, 864, 248078, 248453, 30745, 7139, 248079, 2948, 248453, 37182, 353, 3192, 61015, 1185, 248078, 248453, 248079, 35, 248453, 468, 248453, 330, 30521, 27369, 273, 229465, 248079, 863, 27369, 248453, 30745, 3512, 284]`
- tokens: `['▁Tum', '▁chik', '▁jay', '<unk>', 'une', '▁yak', '▁ang', 'k', 'imo', 'y', 'ø', '▁biy', '▁mama', ',', '▁yak', 'ø', '▁nø', 'ko', '▁iy', '▁xix', '▁ju', 'y', 'ø', ',', '▁y', 'ø', 'ts', 'ø', '▁bi', '▁mats', 'øk', 'pa', '▁anji', ',', '▁ts', 'øk', 'ø', '▁biy', '▁xi', '...']`
- decoded: `Tum chik jay<unk>une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø bi…`

**ByT5 (pure byte-level)** — 114 tokens, round-trip ✅
- ids: `[87, 120, 112, 35, 102, 107, 108, 110, 35, 109, 100, 124, 229, 131, 156, 120, 113, 104, 35, 124, 100, 110, 35, 100, 113, 106, 110, 108, 112, 114, 124, 198, 187, 35, 101, 108, 124, 35, 112, 100] ...`
- tokens: `['T', 'u', 'm', ' ', 'c', 'h', 'i', 'k', ' ', 'j', 'a', 'y', 'â', '\x80', '\x99', 'u', 'n', 'e', ' ', 'y', 'a', 'k', ' ', 'a', 'n', 'g', 'k', 'i', 'm', 'o', 'y', 'Ã', '¸', ' ', 'b', 'i', 'y', ' ', 'm', 'a'] ...`
- decoded: `Tum chik jay’une yak angkimoyø biy mama, yakø nøko iy xix juyø, yøtsø bi matsøkpa anji, tsøkø biy xi…`

---
### eng — English

**Source text (first 100 chars):**
> We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…

**Tachiwin (ours)** — 34 tokens, round-trip ✅
- ids: `[7117, 315, 2700, 321, 5670, 610, 319, 5722, 62133, 49653, 900, 326, 4696, 46036, 332, 4442, 915, 39532, 14031, 58089, 1567, 327, 10867, 332, 4011, 2271, 30132, 43909, 1811, 319, 5722, 62133, 321, 1506]`
- tokens: `['WeĠ', 'B', 'uyĠ', 'H', 'ous', 'esĠ', 'F', 'arm', 'ingtonĠ', 'Hill', 's,Ġ', 'M', 'IĠ', '|ĠA', 'S', 'AP', 'ĠC', 'ashĠ', 'HomeĠ', 'Buy', 'ersĠ', 'N', 'eedĠtoĠ', 'S', 'ellĠ', 'AĠ', 'HouseĠ', 'Fast', 'ĠinĠ', 'F', 'arm', 'ingtonĠ', 'H', 'âĢ¦']`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

**GPT-2** — 25 tokens, round-trip ✅
- ids: `[1135, 11763, 34336, 11272, 9557, 14379, 11, 15789, 930, 46199, 16210, 5995, 11763, 364, 10664, 284, 25688, 317, 2097, 12549, 287, 11272, 9557, 367, 1399]`
- tokens: `['We', 'ĠBuy', 'ĠHouses', 'ĠFarm', 'ington', 'ĠHills', ',', 'ĠMI', 'Ġ|', 'ĠASAP', 'ĠCash', 'ĠHome', 'ĠBuy', 'ers', 'ĠNeed', 'Ġto', 'ĠSell', 'ĠA', 'ĠHouse', 'ĠFast', 'Ġin', 'ĠFarm', 'ington', 'ĠH', 'âĢ¦']`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 24 tokens, round-trip ✅
- ids: `[1687, 11544, 58759, 18945, 4910, 25964, 11, 18983, 765, 67590, 23139, 5492, 89807, 14998, 311, 43163, 362, 4783, 17737, 304, 18945, 4910, 473, 1981]`
- tokens: `['We', ' Buy', ' Houses', ' Farm', 'ington', ' Hills', ',', ' MI', ' |', ' ASAP', ' Cash', ' Home', ' Buyers', ' Need', ' to', ' Sell', ' A', ' House', ' Fast', ' in', ' Farm', 'ington', ' H', '…']`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

**GPT-4o / GPT-5.x (o200k_base)** — 24 tokens, round-trip ✅
- ids: `[2167, 13134, 82457, 21684, 8303, 30270, 11, 32682, 1022, 94503, 25088, 6136, 104136, 19792, 316, 48493, 355, 7826, 21597, 306, 21684, 8303, 487, 1131]`
- tokens: `['We', ' Buy', ' Houses', ' Farm', 'ington', ' Hills', ',', ' MI', ' |', ' ASAP', ' Cash', ' Home', ' Buyers', ' Need', ' to', ' Sell', ' A', ' House', ' Fast', ' in', ' Farm', 'ington', ' H', '…']`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

**Gemma 4** — 22 tokens, round-trip ✅
- ids: `[1882, 17151, 64097, 161549, 25008, 236764, 29067, 1109, 94970, 24531, 6863, 103160, 19704, 531, 55409, 562, 5407, 20148, 528, 161549, 640, 237064]`
- tokens: `['We', '▁Buy', '▁Houses', '▁Farmington', '▁Hills', ',', '▁MI', '▁|', '▁ASAP', '▁Cash', '▁Home', '▁Buyers', '▁Need', '▁to', '▁Sell', '▁A', '▁House', '▁Fast', '▁in', '▁Farmington', '▁H', '…']`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

**Meta Muse Glimmer** — 25 tokens, round-trip ✅
- ids: `[2991, 26477, 133232, 28509, 9918, 44637, 24, 30065, 721, 80087, 23267, 8487, 26477, 398, 24302, 328, 67035, 352, 12014, 23041, 310, 28509, 9918, 465, 1456]`
- tokens: `['We', 'ĠBuy', 'ĠHouses', 'ĠFarm', 'ington', 'ĠHills', ',', 'ĠMI', 'Ġ|', 'ĠASAP', 'ĠCash', 'ĠHome', 'ĠBuy', 'ers', 'ĠNeed', 'Ġto', 'ĠSell', 'ĠA', 'ĠHouse', 'ĠFast', 'Ġin', 'ĠFarm', 'ington', 'ĠH', 'âĢ¦']`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

**Mistral Large 3** — 29 tokens, round-trip ❌
- ids: `[4268, 60533, 1072, 38153, 1070, 3802, 8315, 1072, 6671, 1044, 13460, 1124, 6003, 6292, 81758, 14876, 4551, 43231, 69053, 1611, 111631, 1065, 46382, 60658, 1259, 1070, 3802, 8315, 1072]`
- tokens: `['We', 'Buy', 'H', 'ouses', 'F', 'arm', 'ington', 'H', 'ills', ',', 'MI', '|', 'AS', 'AP', 'Cash', 'Home', 'Bu', 'yers', 'Need', 'to', 'Sell', 'A', 'House', 'Fast', 'in', 'F', 'arm', 'ington', 'H']`
- decoded: `WeBuyHousesFarmingtonHills,MI|ASAPCashHomeBuyersNeedtoSellAHouseFastinFarmingtonH`

**Qwen3.8** — 24 tokens, round-trip ✅
- ids: `[1596, 10965, 55725, 17888, 4652, 24129, 11, 17925, 735, 64245, 21643, 5211, 85653, 14235, 310, 40673, 357, 4526, 16778, 303, 17888, 4652, 462, 1873]`
- tokens: `['We', 'ĠBuy', 'ĠHouses', 'ĠFarm', 'ington', 'ĠHills', ',', 'ĠMI', 'Ġ|', 'ĠASAP', 'ĠCash', 'ĠHome', 'ĠBuyers', 'ĠNeed', 'Ġto', 'ĠSell', 'ĠA', 'ĠHouse', 'ĠFast', 'Ġin', 'ĠFarm', 'ington', 'ĠH', 'âĢ¦']`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

**DeepSeek-V4-Flash** — 25 tokens, round-trip ✅
- ids: `[2581, 26301, 83962, 21523, 25551, 33460, 14, 33691, 369, 120967, 32742, 9278, 26301, 387, 21017, 304, 74261, 334, 7419, 28352, 295, 21523, 25551, 437, 1248]`
- tokens: `['We', 'ĠBuy', 'ĠHouses', 'ĠFarm', 'ington', 'ĠHills', ',', 'ĠMI', 'Ġ|', 'ĠASAP', 'ĠCash', 'ĠHome', 'ĠBuy', 'ers', 'ĠNeed', 'Ġto', 'ĠSell', 'ĠA', 'ĠHouse', 'ĠFast', 'Ġin', 'ĠFarm', 'ington', 'ĠH', 'âĢ¦']`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

**GLM-5.2** — 24 tokens, round-trip ✅
- ids: `[1654, 11287, 57265, 18408, 4805, 24843, 11, 18446, 760, 66006, 22281, 5379, 87973, 14646, 311, 41826, 362, 4678, 17267, 304, 18408, 4805, 472, 1940]`
- tokens: `['We', 'ĠBuy', 'ĠHouses', 'ĠFarm', 'ington', 'ĠHills', ',', 'ĠMI', 'Ġ|', 'ĠASAP', 'ĠCash', 'ĠHome', 'ĠBuyers', 'ĠNeed', 'Ġto', 'ĠSell', 'ĠA', 'ĠHouse', 'ĠFast', 'Ġin', 'ĠFarm', 'ington', 'ĠH', 'âĢ¦']`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

**Kimi K2.6** — 24 tokens, round-trip ✅
- ids: `[2201, 17588, 88386, 22491, 9498, 30591, 11, 29197, 950, 91405, 34141, 9129, 105729, 19879, 308, 75696, 401, 9180, 23993, 306, 22491, 9498, 602, 4635]`
- tokens: `['We', 'ĠBuy', 'ĠHouses', 'ĠFarm', 'ington', 'ĠHills', ',', 'ĠMI', 'Ġ|', 'ĠASAP', 'ĠCash', 'ĠHome', 'ĠBuyers', 'ĠNeed', 'Ġto', 'ĠSell', 'ĠA', 'ĠHouse', 'ĠFast', 'Ġin', 'ĠFarm', 'ington', 'ĠH', 'âĢ¦']`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

**NLLB-200** — 29 tokens, round-trip ❌
- ids: `[2820, 63119, 2108, 13642, 10956, 15431, 3898, 137387, 248079, 72334, 15455, 70, 230716, 121180, 10808, 63119, 1044, 48014, 202, 75429, 70, 34500, 88780, 108, 10956, 15431, 3898, 166, 284]`
- tokens: `['▁We', '▁Buy', '▁Ho', 'uses', '▁Far', 'ming', 'ton', '▁Hills', ',', '▁MI', '▁|', '▁A', 'SAP', '▁Cash', '▁Home', '▁Buy', 'ers', '▁Need', '▁to', '▁Sell', '▁A', '▁House', '▁Fast', '▁in', '▁Far', 'ming', 'ton', '▁H', '...']`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

**ByT5 (pure byte-level)** — 103 tokens, round-trip ✅
- ids: `[90, 104, 35, 69, 120, 124, 35, 75, 114, 120, 118, 104, 118, 35, 73, 100, 117, 112, 108, 113, 106, 119, 114, 113, 35, 75, 108, 111, 111, 118, 47, 35, 80, 76, 35, 127, 35, 68, 86, 68] ...`
- tokens: `['W', 'e', ' ', 'B', 'u', 'y', ' ', 'H', 'o', 'u', 's', 'e', 's', ' ', 'F', 'a', 'r', 'm', 'i', 'n', 'g', 't', 'o', 'n', ' ', 'H', 'i', 'l', 'l', 's', ',', ' ', 'M', 'I', ' ', '|', ' ', 'A', 'S', 'A'] ...`
- decoded: `We Buy Houses Farmington Hills, MI | ASAP Cash Home Buyers Need to Sell A House Fast in Farmington H…`

---
### spa — Español

**Source text (first 100 chars):**
> En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…

**Tachiwin (ours)** — 29 tokens, round-trip ✅
- ids: `[1903, 1261, 55531, 365, 33192, 4537, 802, 10428, 542, 5791, 1335, 4243, 772, 9261, 703, 2582, 4579, 1073, 3915, 951, 28611, 11851, 13779, 1393, 665, 1495, 649, 822, 1506]`
- tokens: `['EnĠ', 'suĠ', 'intervenciÃ³nĠ', 't', 'elevi', 'siv', 'aĠdeĠ', 'hoy', ',Ġ', 'Fran', 'coĠ', 'dij', 'oĠn', 'oĠsab', 'erĠ', 'quÃ©', 'Ġhab', 'ÃŃaĠ', 'hech', 'oĠm', 'alĠconĠ', 'All', 'yĠS', 'he', 'ed', 'y,Ġ', 'ot', 'ra', 'âĢ¦']`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`

**GPT-2** — 34 tokens, round-trip ✅
- ids: `[4834, 424, 14118, 979, 18840, 22884, 271, 12151, 390, 289, 726, 11, 22198, 2566, 7639, 645, 17463, 263, 627, 2634, 387, 65, 29690, 339, 6679, 6428, 369, 43039, 1375, 4716, 11, 267, 9535, 1399]`
- tokens: `['En', 'Ġsu', 'Ġinterven', 'ci', 'Ã³n', 'Ġtelev', 'is', 'iva', 'Ġde', 'Ġh', 'oy', ',', 'ĠFranco', 'Ġdi', 'jo', 'Ġno', 'Ġsab', 'er', 'Ġqu', 'Ã©', 'Ġha', 'b', 'ÃŃa', 'Ġhe', 'cho', 'Ġmal', 'Ġcon', 'ĠAlly', 'ĠShe', 'edy', ',', 'Ġo', 'tra', 'âĢ¦']`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`

**GPT-3.5 / GPT-4 (cl100k_base)** — 24 tokens, round-trip ✅
- ids: `[1737, 924, 86953, 44731, 91065, 10126, 409, 49841, 11, 44943, 66010, 912, 42104, 43388, 55138, 50402, 8811, 390, 82570, 3005, 9497, 11, 46495, 1981]`
- tokens: `['En', ' su', ' interv', 'ención', ' televis', 'iva', ' de', ' hoy', ',', ' Franco', ' dijo', ' no', ' saber', ' qué', ' había', ' hecho', ' mal', ' con', ' Ally', ' She', 'edy', ',', ' otra', '…']`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`

**GPT-4o / GPT-5.x (o200k_base)** — 23 tokens, round-trip ✅
- ids: `[1568, 593, 97873, 33748, 5638, 334, 20502, 11, 75965, 25736, 860, 17890, 18998, 22961, 21245, 3849, 406, 148235, 3627, 12442, 11, 21302, 1131]`
- tokens: `['En', ' su', ' intervención', ' televis', 'iva', ' de', ' hoy', ',', ' Franco', ' dijo', ' no', ' saber', ' qué', ' había', ' hecho', ' mal', ' con', ' Ally', ' She', 'edy', ',', ' otra', '…']`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`

**Gemma 4** — 23 tokens, round-trip ✅
- ids: `[2730, 664, 104554, 83024, 4725, 569, 16229, 236764, 59178, 27901, 951, 25589, 15300, 23575, 23515, 4405, 591, 106394, 2625, 9000, 236764, 21607, 237064]`
- tokens: `['En', '▁su', '▁intervención', '▁televis', 'iva', '▁de', '▁hoy', ',', '▁Franco', '▁dijo', '▁no', '▁saber', '▁qué', '▁había', '▁hecho', '▁mal', '▁con', '▁Ally', '▁She', 'edy', ',', '▁otra', '…']`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`

**Meta Muse Glimmer** — 23 tokens, round-trip ✅
- ids: `[1362, 819, 73357, 37940, 4916, 336, 26543, 24, 63759, 24395, 916, 21858, 18229, 17936, 22028, 5175, 381, 166939, 5517, 13429, 24, 22447, 1456]`
- tokens: `['En', 'Ġsu', 'ĠintervenciÃ³n', 'Ġtelevis', 'iva', 'Ġde', 'Ġhoy', ',', 'ĠFranco', 'Ġdijo', 'Ġno', 'Ġsaber', 'ĠquÃ©', 'ĠhabÃŃa', 'Ġhecho', 'Ġmal', 'Ġcon', 'ĠAlly', 'ĠShe', 'edy', ',', 'Ġotra', 'âĢ¦']`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`

**Mistral Large 3** — 35 tokens, round-trip ❌
- ids: `[2911, 6453, 3586, 1118, 17955, 1243, 10544, 3252, 1275, 1354, 1993, 1104, 2340, 1044, 24558, 64564, 72201, 1346, 43015, 1348, 1233, 14372, 1237, 1097, 1268, 1331, 15218, 1590, 3635, 1405, 6284, 11361, 1044, 1360, 1357]`
- tokens: `['En', 'su', 'inter', 'v', 'enci', 'ó', 'nte', 'lev', 'is', 'iv', 'ade', 'h', 'oy', ',', 'Fran', 'cod', 'ijon', 'os', 'aber', 'qu', 'é', 'hab', 'í', 'a', 'he', 'ch', 'omal', 'con', 'Al', 'ly', 'She', 'edy', ',', 'ot', 'ra']`
- decoded: `Ensuintervencióntelevisivadehoy,FrancodijonosaberquéhabíahechomalconAllySheedy,otra`

**Qwen3.8** — 23 tokens, round-trip ✅
- ids: `[1642, 885, 193484, 86871, 9630, 401, 47112, 11, 42392, 62714, 874, 39650, 40883, 52224, 47644, 8377, 384, 78661, 2838, 9037, 11, 43880, 1873]`
- tokens: `['En', 'Ġsu', 'ĠintervenciÃ³n', 'Ġtelevis', 'iva', 'Ġde', 'Ġhoy', ',', 'ĠFranco', 'Ġdijo', 'Ġno', 'Ġsaber', 'ĠquÃ©', 'ĠhabÃŃa', 'Ġhecho', 'Ġmal', 'Ġcon', 'ĠAlly', 'ĠShe', 'edy', ',', 'Ġotra', 'âĢ¦']`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`

**DeepSeek-V4-Flash** — 25 tokens, round-trip ✅
- ids: `[4378, 498, 28309, 9562, 47504, 278, 7197, 392, 59285, 14, 47708, 85609, 1119, 47461, 38170, 53111, 49401, 7332, 399, 122962, 2566, 11083, 14, 46687, 1248]`
- tokens: `['En', 'Ġsu', 'Ġinterven', 'ciÃ³n', 'Ġtelev', 'is', 'iva', 'Ġde', 'Ġhoy', ',', 'ĠFranco', 'Ġdijo', 'Ġno', 'Ġsaber', 'ĠquÃ©', 'ĠhabÃŃa', 'Ġhecho', 'Ġmal', 'Ġcon', 'ĠAlly', 'ĠShe', 'edy', ',', 'Ġotra', 'âĢ¦']`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`

**GLM-5.2** — 23 tokens, round-trip ✅
- ids: `[1702, 913, 150436, 89223, 9919, 409, 48435, 11, 43592, 64436, 902, 40774, 42046, 53677, 48985, 8640, 390, 80806, 2932, 9310, 11, 45126, 1940]`
- tokens: `['En', 'Ġsu', 'ĠintervenciÃ³n', 'Ġtelevis', 'iva', 'Ġde', 'Ġhoy', ',', 'ĠFranco', 'Ġdijo', 'Ġno', 'Ġsaber', 'ĠquÃ©', 'ĠhabÃŃa', 'Ġhecho', 'Ġmal', 'Ġcon', 'ĠAlly', 'ĠShe', 'edy', ',', 'Ġotra', 'âĢ¦']`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`

**Kimi K2.6** — 33 tokens, round-trip ✅
- ids: `[3050, 1054, 1581, 85, 1313, 9287, 98543, 20306, 511, 324, 1511, 11, 111610, 2694, 18405, 1495, 46311, 262, 1329, 1941, 9918, 16587, 644, 4273, 15510, 454, 150384, 4133, 15299, 11, 298, 3639, 4635]`
- tokens: `['En', 'Ġsu', 'Ġinter', 'v', 'enc', 'iÃ³n', 'Ġtelevis', 'iva', 'Ġde', 'Ġh', 'oy', ',', 'ĠFranco', 'Ġdi', 'jo', 'Ġno', 'Ġsab', 'er', 'Ġqu', 'Ã©', 'Ġhab', 'ÃŃa', 'Ġhe', 'cho', 'Ġmal', 'Ġcon', 'ĠAlly', 'ĠShe', 'edy', ',', 'Ġo', 'tra', 'âĢ¦']`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`

**NLLB-200** — 24 tokens, round-trip ❌
- ids: `[1050, 327, 201184, 58833, 226, 79, 19630, 248079, 102621, 26217, 254, 22283, 12250, 34819, 35976, 1656, 363, 671, 924, 11873, 10110, 248079, 26672, 284]`
- tokens: `['▁En', '▁su', '▁intervención', '▁televisi', 'va', '▁de', '▁hoy', ',', '▁Franco', '▁dijo', '▁no', '▁saber', '▁qué', '▁había', '▁hecho', '▁mal', '▁con', '▁Al', 'ly', '▁She', 'edy', ',', '▁otra', '...']`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`

**ByT5 (pure byte-level)** — 106 tokens, round-trip ✅
- ids: `[72, 113, 35, 118, 120, 35, 108, 113, 119, 104, 117, 121, 104, 113, 102, 108, 198, 182, 113, 35, 119, 104, 111, 104, 121, 108, 118, 108, 121, 100, 35, 103, 104, 35, 107, 114, 124, 47, 35, 73] ...`
- tokens: `['E', 'n', ' ', 's', 'u', ' ', 'i', 'n', 't', 'e', 'r', 'v', 'e', 'n', 'c', 'i', 'Ã', '³', 'n', ' ', 't', 'e', 'l', 'e', 'v', 'i', 's', 'i', 'v', 'a', ' ', 'd', 'e', ' ', 'h', 'o', 'y', ',', ' ', 'F'] ...`
- decoded: `En su intervención televisiva de hoy, Franco dijo no saber qué había hecho mal con Ally Sheedy, otra…`
