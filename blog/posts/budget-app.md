date: 2026-12-27
title.sk: Ako funguje môj rozpočet
title.en: How my budget app works
summary.sk: Appka, ktorá mi každý mesiac odpovie na jednu otázku: koľko mi ostane, keď zaplatím všetko, čo treba.
summary.en: An app that answers one question every month: how much will be left once everything is paid.
tech: Node.js, JavaScript, Docker, PWA, passkey
cover: overview.webp

=== sk ===

Potreboval som jednoduchú vec: stály zoznam platieb, v ktorom si odškrtnem, čo je zaplatené, a hneď vidím, koľko ma ešte čaká. Z toho postupne vznikla appka, ktorú mám v telefóne aj v počítači. Na snímkach sú vymyslené údaje.

## Prehľad mesiaca

Appka sa vždy otvorí na aktuálnom mesiaci. Navrchu je suma, ktorá ostáva voľná, vedľa nej príjmy, výdavky a sporenie. Upozornenie sa ukáže, iba keď treba niečo urobiť: platba je splatná do troch dní, je po termíne alebo niečo prekročilo limit.

![Prehľad mesiaca: voľných 439 €, príjmy, výdavky, sporenie, platby a kreditná karta](overview.webp "Prehľad decembra. Oranžová sú výdavky, modrá sporenie, zelená voľné peniaze.")

## Platby a zostatok

Pravidelné platby sa do nového mesiaca skopírujú samy. Zadám, koľko mám práve na účte, a appka odráta všetko, čo ešte nie je zaplatené. Ak by peniaze nestačili, výsledok je červený. Pri zaplatenej položke sa dá zapísať skutočná suma, takže je vidieť rozdiel oproti plánu.

## Kreditka ako obálka

Kreditka má mesačný limit a zapisujem do nej jednotlivé nákupy. Appka z toho vypočíta, koľko môžem minúť na deň do konca mesiaca a či som pod rovnomerným míňaním alebo nad ním.

![Platby v telefóne: na účte 1 184,30 €, po zaplatení ostane 398,30 €](payments.webp "Platby: čo ešte treba zaplatiť a koľko potom ostane.")
![Kreditná karta v telefóne: ostáva 108,30 € z 300 €](card.webp "Kreditka: ostáva 22 € na deň.")

## Ciele a celý rok

Sporenie sa pripočítava k cieľom a appka odhadne, kedy ich pri rovnakom tempe dosiahnem. Záložka Rok ukáže mesiace vedľa seba.

![Graf príjmov, výdavkov a sporenia od augusta do decembra](year.webp "Vývoj po mesiacoch a súčty za rok.")

## Ako je to spravené

Appku som vytvoril s pomocou [Claude Code](https://claude.com/product/claude-code), nástroja s umelou inteligenciou od firmy Anthropic. Ja som určoval, čo má vedieť, ako má vyzerať a čo treba zmeniť, kód písal Claude.

- Server je malý program v Node.js bez ďalších knižníc a celá appka je jeden HTML súbor. Beží v Dockeri na mojom serveri.
- Údaje sú v jednom súbore JSON. Pri každej zmene ostáva uložená aj predošlá verzia, takže sa dá vrátiť späť.
- Prihlásenie je cez passkey, teda tvárou alebo odtlačkom prsta.
- Appka sa dá pridať na plochu telefónu a funguje aj bez internetu.
- Zmeny z dvoch zariadení sa navzájom potichu neprepíšu. Každé uloženie nesie číslo verzie, a ak medzitým uložilo údaje iné zariadenie, server zmenu odmietne a appka načíta novšie.

## Čo som vynechal

Automatické prepojenie s bankou. Bankové rozhrania sú určené hlavne pre licencované firmy, takže sumy zadávam ručne.

=== en ===

I needed something simple: a fixed list of payments where I tick what is paid and see at once what is still ahead. It slowly grew into an app I have on my phone and on my computer. The app is in Slovak, and the data in the pictures is made up.

## The month at a glance

The app always opens on the current month. At the top is the money that stays free, next to it income, spending and savings. A warning shows up only when something needs doing: a payment is due within three days, is late, or something went over its limit.

![Overview of the month: 439 € free, income, spending, savings, payments and the credit card](overview.webp "December at a glance. Orange is spending, blue is savings, green is free money.")

## Payments and balance

Regular payments are copied into each new month. I enter how much is on the account right now, and the app takes away everything that is not paid yet. If the money would not be enough, the result is red. A paid item can hold the real amount, so the difference from the plan is visible.

## The credit card as an envelope

The credit card has a monthly limit and I write each purchase into it. The app works out how much I can spend per day until the end of the month, and whether I am below or above even spending.

![Payments on a phone: 1,184.30 € on the account, 398.30 € left after paying](payments.webp "Payments: what is still to pay and what will be left.")
![Credit card on a phone: 108.30 € left of 300 €](card.webp "Credit card: 22 € a day left.")

## Goals and the whole year

Savings are added to goals, and the app estimates when I will reach them at the same pace. The year tab shows the months side by side.

![Chart of income, spending and savings from August to December](year.webp "Month by month, with totals for the year.")

## How it is built

I made the app with the help of [Claude Code](https://claude.com/product/claude-code), an AI tool from Anthropic. I decided what it should do, how it should look and what to change, and Claude wrote the code.

- The server is a small Node.js program with no extra libraries, and the whole app is one HTML file. It runs in Docker on my own server.
- The data is one JSON file. Every change also keeps the previous version, so I can go back.
- Login uses a passkey, which means a face or a fingerprint.
- The app can be added to the home screen of a phone and works without internet too.
- Changes from two devices never overwrite each other silently. Every save carries a version number, and if another device saved in the meantime, the server refuses the change and the app loads the newer data.

## What I left out

An automatic link to the bank. Bank interfaces are meant mostly for licensed companies, so I enter the amounts by hand.
