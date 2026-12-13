# musiikkimieli

## Sovelluksen toiminnot

* Käyttäjä pystyy luomaan tunnuksen ja kirjautumaan sisään sovellukseen.
* Käyttäjä pystyy lisäämään sovellukseen musiikkisuosituksia. Lisäksi käyttäjä pystyy muokkaamaan ja poistamaan lisäämiään musiikkisuosituksia.
* Käyttäjä näkee sovellukseen lisätyt musiikkisuosituksia. Käyttäjä näkee sekä itse lisäämänsä että muiden käyttäjien lisäämät musiikkisuosituksia.
* Käyttäjä pystyy etsimään musiikkisuosituksia hakusanalla tai muulla perusteella. Käyttäjä pystyy hakemaan sekä itse lisäämiään että muiden käyttäjien lisäämiä musiikkisuosituksia.
* Sovelluksessa on käyttäjäsivut, jotka näyttävät jokaisesta käyttäjästä tilastoja ja käyttäjän lisäämät musiikkisuosituksia.
* Musiikkisuosituksille on valittavissa useampia luokitteluja. Valittavissa olevat luokittelut tulee määritellä tietokannassa. Käyttäjä voi käyttää luokituksia, kuten genre: pop, rock. Sekä mieliala, kuten iloinen, surullinen, aggressiivinen ja toiveikas.
* Sovelluksessa on pääasiallisen tietokohteen (musiikkisuositksen) lisäksi toissijainen tietokohde, joka täydentää pääasiallista tietokohdetta. Tossijainen tietokohde on kommentti.


## Sovelluksen asennus

Asenna `flask`-kirjasto:

```
$ pip install flask
```

## Salaisen avaimen määrittäminen

Sovellus tarvitsee Flaskin istuntoja varten salaisen avaimen. Luo projektikansioon
`config.py` (samaan kansioon kuin `app.py`) ja lisää siihen:

```python
SECRET_KEY = "oma-salainen-avaimesi"
```

Luo vahva satunnainen avain Pythonilla:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

Kopioi tulostettu arvo `SECRET_KEY`-arvon tilalle. `config.py` on tarkoituksella
lisätty `.gitignore`-tiedostoon: älä lisää sitä GitHubiin tai jaa avainta muille.

Luo tietokannan taulut ja lisää alkutiedot:

```
$ sqlite3 database.db < schema.sql
```

Voit käynnistää sovelluksen näin:

```
$ flask run
```

## Suuren testiaineiston luominen

Luo oletusaineisto:

```
$ python seed.py
```

Oletuksena skripti luo 1000 käyttäjää, 1 000 000 kappalesuositusta ja
10 000 000 kommenttia.

Skripti poistaa aikaisemmat käyttäjät, suositukset, kommentit, vastaukset ja
luokittelut testiaineiston luomisen yhteydessä.

## Suuren tietomäärän käsittely

Suorituskykyä testattiin SQLite-tietokannalla, jossa oli 1000 käyttäjää,
1 000 000 kappalesuositusta ja 10 000 000 kommenttia. Mittaukset tehtiin
suosituksen sivuilla `/item/1`–`/item/5`. Ennen mittauksia ilman indeksiä
poistettiin `comments.item_id`-indeksi.

Ennen indeksi:
item/1 : `0,79` s
Item/2 : `0,75` s
Item/3 : `0,76` s
item/4 : `0,79` s
item/5 : `0,76` s

Indeksin kanssa ajat näkyivät `0,00` sekuntina, todennäköisesti siksi, että aika
pyöristettiin alaspäin.
