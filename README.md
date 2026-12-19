# Fluid Eight: WordPress-thema

Eigen blokthema voor fluideight.be. Geen pagebuilder en geen zware plugins. Je past teksten en foto's aan in de gewone WordPress-editor.

Het thema staat in `wp-content/themes/fluid-eight/`.

## Installeren

1. Zip de map `fluid-eight`. De zip moet de map zelf bevatten, niet enkel de bestanden erin.
2. Ga in WordPress naar **Weergave → Thema's → Nieuw thema → Thema uploaden** en activeer het.
3. Zet de taal op Nederlands (België) via **Instellingen → Algemeen**. Dan breekt de browser lange woorden correct af.
4. Maak een pagina **Home**. WordPress stelt patronen voor: kies **Startpagina Fluid Eight**.
5. Maak een pagina **Contact** (slug `contact`) en kies het patroon **Contactpagina**.
6. Ga naar **Instellingen → Lezen**, kies "Een statische pagina" en selecteer Home als startpagina.
7. Zet **Instellingen → Permalinks** op "Berichtnaam".

## Nog in te vullen

Alles tussen [vierkante haken] is een tijdelijke tekst. Zoek op `[` in de editor.

- [ ] Je voornaam (hero, over mij)
- [ ] Telefoonnummer en e-mail (hero, contactpagina, footer). Nu staat er `0470 00 00 00` en `hallo@fluideight.be`
- [ ] Adres en ondernemingsnummer in de footer (Site-editor → Patronen → Footer)
- [ ] Je foto bij "Over mij": een echte foto, geen stockbeeld
- [ ] "Over mij"-tekst in je eigen woorden
- [ ] Welke advertentieplatformen je doet (nu: [Google en Meta])
- [ ] Concrete termijnen: duur van het kennismakingsgesprek, reactietijd, wanneer je evalueert
- [ ] FAQ: hoe je met klantgegevens en AI omgaat, je regio
- [ ] Privacyverklaring op `/privacy/`
- [ ] Vraag Surfing Elephant of je hen bij naam mag vermelden in "Waar ik nu aan werk", en pas de tekst aan zodra de nieuwe site live is

## Projecten

Het patroon **Projecten** ("Waar ik nu aan werk") staat op de startpagina na de diensten. Voor een tweede project dupliceer je het lichte vlak in de editor. Noem geen cijfers zonder toestemming van de klant.

## Contactformulier

Neem een lichte formulierplugin, bijvoorbeeld WPForms Lite of Contact Form 7, en vervang het lichtblauwe blok op de contactpagina door het formulier. UX-richtlijnen:

- Vraag zo weinig mogelijk: naam, e-mail, telefoon (optioneel), "Waarmee kan ik helpen?". Elk extra veld kost aanvragen.
- Zet labels boven de velden, niet als grijze tekst ín het veld.
- Knoptekst: "Verstuur bericht". De bevestiging zegt wat er nu gebeurt ("Bedankt, ik antwoord binnen …").
- Gebruik geen CAPTCHA-puzzel. Een honeypot of Cloudflare Turnstile houdt spam tegen zonder je bezoekers lastig te vallen.

## Ontwerpkeuzes

- **Eén doel per pagina.** Elke sectie eindigt bij hetzelfde: een kennismakingsgesprek plannen. De knop heeft overal dezelfde tekst. De Contact-knop blijft rechtsboven staan, ook op gsm.
- **Telefoon en e-mail staan meteen in de hero.** Veel zaakvoerders bellen liever dan een formulier in te vullen.
- **De lus (de acht).** Het enige grafische element met karakter: strategie en uitvoering als één doorlopende cyclus, wat ook de naam verklaart. De lus tekent zichzelf één keer als je ernaartoe scrolt. Wie "beperk beweging" heeft aangezet in het besturingssysteem, ziet ze stil.
- **Bewust vermeden**, omdat het templategevoel geeft: dienstenkaartjes met icoontjes, testimonial-carrousels, labels in hoofdletters boven elke kop, gradients, fade-in op elke sectie.
- **Toegankelijkheid:** contrast volgens WCAG AA, zichtbare focusrand, FAQ met native `<details>` (werkt zonder JavaScript), en geen tekst in afbeeldingen.
- **Snelheid en privacy:** fonts staan in het thema zelf, dus er gaat geen verkeer naar Google. Geen jQuery en geen sliders.

## Stijl

Standaard gebruikt het thema **Studio**, geïnspireerd op de beeldtaal van iO Digital: één geometrische letter (Manrope) in medium gewicht, zandroze vlakken met witte kaarten, zwarte pilknoppen en elektrisch blauw als accent.

| Rol | Keuze |
|---|---|
| Letter | Manrope 500 (koppen en tekst) |
| Bijna zwart | `#222224` |
| Accent | `#1F1FD8` |
| Vlak | `#F1EAE5` |

Drie alternatieven zitten als stijlvariatie in het thema (Weergave → Editor → Stijlen):

- **Studio Lus**: Studio met een grote acht naast de hero-titel die zichzelf tekent (vanaf 1100 px breed) en een blauwe slotband.
- **Studio Donker**: Studio in een donkere versie.
- **Kobalt**: Schibsted Grotesk zwaar, kobaltblauwe vlakken, roze accent.

## Logo

Het logo staat in de header als HTML-blok: de acht als lijn naast de naam. Bij het laden tekent de lus zich en maakt een punt één ronde, bij hover of focus opnieuw. Wie "beperk beweging" aanzet, ziet het logo stil. De favicon (`assets/favicon.svg`) gebruikt hetzelfde teken.

Alle fonts vallen onder de SIL Open Font License (zie `assets/fonts/`).
