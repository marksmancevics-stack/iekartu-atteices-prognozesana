# Rezultāti un secinājumi

## 1. Kas ir šie dati un no kurienes tie nāk?

Šajā darbā izmantoju AI4I 2020 Predictive Maintenance datu kopu no UCI Machine Learning Repository. Tajā ir 10 000 ierakstu par rūpnieciskas frēzēšanas iekārtas darbību. Katrā rindā ir iekārtas tips, gaisa un procesa temperatūra, rotācijas ātrums, griezes moments, instrumenta nolietojums un atteices atzīmes.

Dati ir sintētiski, tas nozīmē, ka tie ir izveidoti, imitējot iekārtas darbību, nevis savākti no vienas īstas rūpnīcas. Datu kopa ir pieejama ar CC BY 4.0 licenci. Avota saite un lejupielādes datums ir norādīts failā `dati/AVOTS.txt`.

## 2. Kas ar datiem bija nepareizi un ko es izdarīju?

Sākotnējā failā bija 10 000 rindu. Tajā nebija tukšu vērtību vai pilnīgi vienādu rindu, un datu tipi bija nolasāmi. Tomēr atradu vienu problēmu: 27 rindās kopējā `Machine failure` atzīme nesakrita ar piecu atteices veidu kolonnām (`TWF`, `HDF`, `PWF`, `OSF`, `RNF`). Pēc datu kopas apraksta kopējai atteices atzīmei jābūt 1, ja ir atzīmēts vismaz viens atteices veids.

Es šīs 27 rindas izņēmu, jo nevarēju droši noteikt, kura atzīme tajās ir pareiza. Pārbaudīju arī skaitlisko kolonnu tipus un noņēmu ID laukus un piecu atteices veidu kolonnas no modeļa datiem. ID nav sensoru mērījumi, bet atteices veidu kolonnas jau atklāj informāciju par notikušo problēmu, tāpēc tās nedrīkst izmantot kā modeļa ievaddatus.

Pēc tīrīšanas palika **9 973 rindas**. Sākotnējais CSV fails mapē `dati/` netika mainīts; sakārtotie dati tika saglabāti failā `tirs.csv`.

## 3. Ko modelis prognozē un cik labi tas strādā?

Modelis prognozē, vai iekārtai konkrētajā ierakstā ir atteice (`Machine failure = 1`) vai nav (`Machine failure = 0`). Izmantots Random Forest modelis ar 100 lēmumu kokiem. Dati tika sadalīti 75% apmācībai un 25% pārbaudei. Pārbaudes daļā bija 2 494 ieraksti.

| Rādītājs | Rezultāts |
|---|---:|
| Modeļa precizitāte | **98,40%** |
| Bāzes līnijas precizitāte | **96,67%** |
| Precizitāte atteices prognozēm | **97,78%** |
| Atpazīto reālo atteiču daļa | **53,01%** |
| Pareizi atpazītas atteices | 44 |
| Nepamatotas trauksmes | 1 |
| Nepamanītas atteices | 39 |

Bāzes līnija vienmēr izvēlas biežāko atbildi apmācības datos. Šajā datu kopā daudz biežāk ir ieraksti bez atteices, tāpēc šī vienkāršā pieeja sasniedz 96,67%. Modelis to pārspēj un sasniedz 98,40% precizitāti.

Tomēr ar kopējo precizitāti vien nepietiek. Pārbaudes datos bija 83 īstas atteices, bet modelis atpazina tikai 44 un 39 palaida garām. Tātad tas atrod tikai aptuveni pusi no reālajām atteicēm. Tas ir svarīgi, jo augstā kopējā precizitāte daļēji ir saistīta ar to, ka lielākā daļa ierakstu ir bez atteices.

## 4. Kā es izmantotu modeļa prognozi reālā sistēmā?

Ja modelis prognozētu iespējamu atteici, sistēma nosūtītu brīdinājumu tehniskajam darbiniekam. Tehniķis pārbaudītu temperatūru, rotācijas ātrumu, griezes momentu un iekārtas stāvokli, un tikai pēc pārbaudes lemtu, vai vajadzīga apkope. Modelis pats neizslēgtu iekārtu un nepieņemtu gala lēmumu.

## 5. Kas notiek, ja modelis kļūdās?

**Nepamatota trauksme:** modelis paziņo par atteici, bet patiesībā iekārta darbojas normāli. Tehniķim jātērē laiks liekai pārbaudei, un var aizkavēties citi darbi. Pārbaudes datos šāda kļūda bija 1 reizi.

**Nepamanīta problēma:** modelis pasaka, ka atteices nav, lai gan tā patiesībā ir. Iekārta var turpināt darboties bojāta, kas var novest pie neplānotas dīkstāves, lielākiem bojājumiem vai papildu remonta izmaksām. Pārbaudes datos modelis palaida garām 39 atteices.

Šajā piemērā nepamanīta problēma ir sliktāka, jo tās sekas var būt daudz dārgākas par vienu lieku pārbaudi. Rezultāti arī parāda, ka modelis vēl nav pietiekami drošs, lai uz to paļautos bez papildu pārbaudēm.

## 6. Ko ar šo modeli nedrīkst darīt?

Ar šo modeli nedrīkst automātiski vadīt vai izslēgt īstu ražošanas iekārtu, kā arī nedrīkst izmantot tā prognozi kā pierādījumu, ka iekārta ir droša. Dati ir sintētiski, turklāt pārbaudes datos modelis palaida garām 39 no 83 atteicēm. Tāpēc to var izmantot tikai kā papildu brīdinājuma rīku, nevis kā drošības sistēmu vai tehniķa aizvietotāju.

## Pašvērtējums

Man izdevās sakārtot datus, uztrenēt modeli un salīdzināt tā rezultātu ar vienkāršu bāzes līniju. Neizdevās panākt, ka modelis atpazīst visas atteices, tāpēc uz tā prognozēm nevar pilnībā paļauties. Nākamreiz es mēģinātu uzlabot atteiču atpazīšanu un pārbaudītu modeli arī ar īstiem iekārtu datiem.
