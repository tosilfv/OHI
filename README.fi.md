# OHI – Lännessä on tilaa

[English](README.md) · [Arkkitehtuuri](docs/ARCHITECTURE.md) · [Tekijät](CREDITS.md)

**Versio 0.1.0** · Ensimmäinen pelattava kohtaus · Python / Pygame · MIT + CC0

Länsi on suuri. Ohilla ei ole kiire.

OHI on rauhallinen, sivusuunnassa etenevä lännenpeli tavallisesta suomalaisesta lehmipojasta Amerikan lännessä. Tutki maailmaa omaan tahtiisi ilman ammuskelua, selviytymismittareita, pakollisia tehtäviä tai pisteiden keräämistä. Ensimmäinen julkaisu alkaa pienestä: yksi mies, nuotio ja yötaivas.

![Ohi kuutamoisella nuotiopaikalla](docs/images/camp-preview.jpg)

<details>
<summary><strong>▶ Play – katso animaatio</strong></summary>

![Ohi nousee, kävelee, palaa ja istuutuu nuotiolle](docs/images/camp-demo.gif)

*Yhdentoista sekunnin toistuva esittely, joka on koottu pelin omasta grafiikasta ja liikkumislogiikasta. GIF on äänetön.*

</details>

> ”Minne matka?”
>
> ”Ohi.”

## Mitä pelissä voi tehdä nyt?

- Istua kuutamoisella nuotiopaikalla, katsella elävää tulta ja kuunnella hiljaista, ajoittaista rätinää.
- Nousta, kävellä kumpaankin suuntaan ja palata nuotiokivelle.
- Tutkia ensimmäistä kohtausta ilman käyttöliittymämittareita, tavoitteita tai keskeytyksiä.

Kuusivaiheisessa kävelyssä tukijalka on ankkuroitu ja kävely alkaa vasemmalla jalalla kumpaankin suuntaan. Julkaisu säilyttää hyväksytyn prototyypin 14 toiminnan ja aineistot. Muita hahmoja, keskusteluja tai viereisiä maisemia ei vielä ole. Yllä oleva vuoropuhelu on esimerkki suunnitellusta huumorista, ei pelissä jo toteutettu keskustelu.

## Pelin käynnistäminen

Käytä Pythonin versiota 3.12 tai 3.13. Lataa tai kloonaa repositorio, avaa terminaali projektin juurikansiossa ja suorita käyttöjärjestelmäsi mukaiset komennot.

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m ohi
```

**Linux / macOS**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m ohi
```

Jos Pygame on jo asennettu käytössä olevaan Python-ympäristöön, riittää `python -m ohi` tai `python main.py`. Riippuvuuksien asentamisen jälkeen pelaamiseen ei tarvita verkkoyhteyttä, tekoälypalvelua tai käyttäjätiliä.

| Näppäin | Toiminto |
|---|---|
| Enter | Nouse; istuudu seistessäsi paikallaan nuotiokiven lähellä |
| Vasen/oikea nuoli | Kävele |
| Ikkunan sulkeminen | Lopeta |

Ensimmäisen maiseman reunalta pääsee takaisin vastakkaisella nuolella. Seuraavaa maisemaa ei vielä ole.

## Ihminen ohjaa, tekoäly toteuttaa

OHI on harrastepeli ja kokeilu ihmisen ja tekoälyn yhteistyöstä. [Toni Silfver](https://github.com/tosilfv) ohjaa projektia, ChatGPT toteuttaa sitä. Yhteinen tavoite on tehdä hyvä peli.

| Vastuu | Toteuttaja |
|---|---|
| Alkuperäinen idea, pelisuunnittelu, sisältö ja vaatimukset | Toni Silfver |
| Tuotanto, visuaalinen ja äänellinen ohjaus sekä kehityspäätökset | Toni Silfver |
| Pelitestaus, hyväksymiskriteerit ja muutosten hyväksyminen | Toni Silfver |
| Ohjelmistoarkkitehtuuri, ohjelmointi ja virheenkorjaukset | ChatGPT (OpenAI) |
| Automaattiset testit, tekninen dokumentaatio sekä grafiikan, animaatioiden ja äänten toteutus | ChatGPT (OpenAI), Tonin ohjauksessa |

Tämän julkaisun lähdekoodi ja automaattiset testit ovat ChatGPT:n tuottamia. Toni arvioi pelattavat versiot ja päättää niiden hyväksymisestä. Esimerkiksi kävelyanimaatiossa hän havaitsi tukijalan liukumisen ja määritteli halutun toiminnan. ChatGPT korjasi toteutuksen ja lisäsi automaattiset tarkistukset; Toni arvioi lopputuloksen pelissä.

Uusien ominaisuuksien on tarkoitus säilyttää aiemmin hyväksytty toiminta. Regressiotestit auttavat havaitsemaan sen tahattoman rikkoutumisen. Käytännön pelitestaus puolestaan arvioi asioita, joita automaattiset testit eivät yksin pysty varmistamaan, kuten maisemien jatkuvuutta ja liikkeen tuntumaa. Tekoälyn tuottama koodi voi sisältää virheitä.

## Arkkitehtuuri ja testit

Pelaajan tila, liikkuminen, piirtäminen, äänet ja pelisilmukka on erotettu omiin moduuleihinsa. Liikkumislogiikkaa voidaan testata ilman Pygamea. [Arkkitehtuurikuvaus](docs/ARCHITECTURE.md) esittelee moduulit ja suunnitteluperiaatteet.

Suorita testit projektin juurikansiossa samassa ympäristössä kuin peli:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -v
```

Linuxissa/macOS:ssa vastaava komento on `.venv/bin/python -m unittest discover -v`. Jos käytät valmista Python-ympäristöä, riittää `python -m unittest discover -v`.

Testit tarkistavat aineistotiedostojen tiivisteet, liikkumisen ehdot ja prototyypistä 14 tallennetut vertailutulokset. Erillinen Pygame-testi tarkistaa piirtämistä ja ääniä ilman näkyvää ikkunaa, kun Pygame on asennettu. GitHub Actions on määritetty suorittamaan testit Windowsissa ja Linuxissa Pythonin versioilla 3.12 ja 3.13.

## Matka jatkuu

Maailma kasvaa maisema kerrallaan. Suunnitelmissa on yhtenäisiä maisemia, vesistöjä, asutusta, töitä, kullanetsintää, hevosia, matkustamista tuttuihin paikkoihin sekä omaleimaisia hahmoja ja mieleenpainuvia keskusteluja. Nämä eivät vielä kuulu versioon 0.1.0. Seuraava vaihe on viereinen maisema ja siirtymä sen puolelle.

Lännen päähän saapumiselle ei ole määräaikaa. Ohi ei ole sellaista pyytänyt.

## Lisenssit ja tekijät

- **Lähdekoodi, testit ja kirjallinen dokumentaatio:** [MIT-lisenssi](LICENSE).
- **Pelin oma grafiikka, hahmokuvat, nuotioäänet ja visuaaliset esittelyt:** [CC0 1.0 Universal](assets/LICENSE) siltä osin kuin projektin omistajalla on niihin tarvittavat oikeudet.
- **Ulkopuoliset riippuvuudet:** säilyttävät omat lisenssinsä; Pygame asennetaan erikseen.

Katso [tekijätiedot](CREDITS.md). Projekti ei ole OpenAI:n virallinen tuote.
