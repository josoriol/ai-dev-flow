# ai-dev-flow

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Version](https://img.shields.io/badge/version-0.1.0-informational)
![Claude Code](https://img.shields.io/badge/Claude%20Code-plugin-orange)
![Kiro](https://img.shields.io/badge/Kiro-power-purple)

**Un flux de desenvolupament integrat perquè tot l'equip entengui el codi que genera la IA.**

Funciona a [Claude Code](https://code.claude.com) i a [Kiro](https://kiro.dev), a partir d'una única font comuna. Pensat per a equips on els perfils júnior es troben amb codi generat que no saben explicar ni depurar.

## El problema

Quan la IA escriu el codi, el desenvolupador pot acabar amb codi que funciona però que no entén. Després costa resoldre dubtes, revisar-lo i arreglar-hi errors. `ai-dev-flow` fa que cada canvi deixi rere seu un pla, patrons documentats i una manera concreta de verificar-lo.

## Què fa

Quan un desenvolupador demana un canvi de codi, l'agent segueix aquest flux sense que ningú hagi d'invocar res:

```
Triatge → Aclarir → Pla (confirmació) → Implementar → Registrar patrons → Guia de verificació
```

| Pas | Què fa |
|---|---|
| **Triatge** | Distingeix canvi trivial, bug o funcionalitat. Els trivials i els bugs segueixen un camí curt. |
| **Aclarir** | Fa preguntes agrupades i iteratives només quan hi ha ambigüitat real, amb una opció recomanada. |
| **Pla** | Per a funcionalitats, proposa un pla i s'atura. El desenvolupador el confirma, l'ajusta o l'omet. |
| **Implementar** | Aplica una escala de reutilització (el que ja existeix, llibreria estàndard, funcionalitat nativa, codi nou) i principis de Clean Code, amb una regla de prioritat quan entren en conflicte. |
| **Registrar patrons** | Consulta `docs/patterns` abans d'implementar i documenta els patrons, eines i decisions nous, amb el motiu. |
| **Marcar al codi** | Cada mètode que aplica un patró documentat ho indica al seu comentari (`Pattern: <nom> (docs/patterns/<slug>.md)`), perquè el desenvolupador sàpiga on consultar-lo. |
| **Guia de verificació** | Acaba amb passos per provar, casos funcionals, punts de fallada possibles i un resum que explica com funciona el canvi. |

El pla no és obligatori: queda a criteri del desenvolupador perquè el flux de correcció ràpida de bugs també sigui àgil.

### Documentació inicial d'un projecte existent

En un projecte que encara no té `docs/patterns/` ni `docs/tools/`, demana *"Documenta el projecte"* (o *"documenta el proyecto"*, *"bootstrap docs"*). La skill `bootstrap-docs`:

1. Revisa els manifests de dependències, el README, la CI, l'estructura i una mostra del codi.
2. Proposa un inventari de patrons (només els que es repeteixen almenys en dos llocs reals), eines i inconsistències, i **s'atura** perquè el confirmis.
3. Escriu `docs/patterns/` i `docs/tools/` amb els seus índexs, amb exemples copiats del codi real.

No modifica el codi font. Els marcadors `Pattern:` els afegeix `dev-flow` quan es toca cada mètode, o en una passada a part si la demanes.

### Revisió de comprensió abans de pujar (opcional)

Un últim control, a part del flux: s'entén el codi sense saber què volies fer? Demana *"Fes la revisió de comprensió dels meus canvis pendents"* (o *"revisión de comprensión"*, *"comprehension review"*). La skill `comprehension-review`:

1. **Lectura cega:** un subagent amb context net llegeix només el codi pendent de pujar (commits no pujats, canvis sense commit i fitxers nous). No llegeix `docs/plans/` ni els missatges de commit, perquè revelarien la intenció.
2. **Informe en llenguatge planer**, pensat també per a perfils poc tècnics: què fan els canvis, el comportament pas a pas, les dades afectades, **què no ha entès** i els possibles riscos.
3. **Comparació opcional:** si vols, l'agent compara l'informe amb el pla o amb el que li expliques, i proposa com fer que el codi ho digui (noms, comentaris, tests).

No modifica mai el codi. Si vols aplicar els suggeriments, passa per `dev-flow`. Funciona millor en una sessió nova, però si la conversa ja conté la feina, l'aïllament el garanteix el subagent.

## Com funciona

Una skill o un power per si sols no garanteixen que s'activin, així que hi ha dues capes:

1. **Router sempre actiu** (`core/router.md`, uns 20 línies): diu a l'agent que qualsevol canvi de codi passa per `dev-flow`.
2. **Skill `dev-flow`**, que carrega el contingut de cada fase només quan hi arriba, per no gastar context.

Cada funcionalitat crea `docs/plans/<nom>.md` amb una llista de progrés que sobreviu a les compactacions de context.

L'eina és agnòstica de llenguatge i de framework: les ordres de build i test es descobreixen del projecte, mai se suposen.

## Instal·lació

### Claude Code

```
/plugin marketplace add <url-o-ruta-d-aquest-repositori>
/plugin install ai-dev-flow@ai-dev-flow-marketplace
```

El router s'injecta amb un hook `SessionStart` (inici, represa, `/clear` i després de compactar). El hook fa servir `cat`; en Windows requereix Git Bash.

### Kiro IDE

1. **Power:** a Powers, tria *Add Custom Power*, després *Import power from a folder* (o *from GitHub*) i selecciona `kiro/power/`.
2. **Router:** copia `kiro/steering/dev-flow-router.md` a `.kiro/steering/` del projecte (o a `~/.kiro/steering/` per a tots) i fes-hi commit.

## Prova ràpida

Amb el paquet instal·lat, demana per exemple:

- *"Afegeix un endpoint per exportar els clients a CSV"* → triatge, preguntes si cal, pla i **aturada** per confirmar.
- *"Arregla l'error del login quan el token ha caducat"* → camí de bug: reproduir, causa arrel, canvi mínim i test de regressió.
- *"Canvia el text del botó a Desa"* → implementació directa.
- *"Documenta el projecte"* → inventari de patrons i eines i **aturada** per confirmar abans d'escriure `docs/`.
- *"Fes la revisió de comprensió dels meus canvis pendents"* → informe d'un lector sense context i, si vols, comparació amb el que pretenies.

## Estructura del repositori

```
core/                  FONT ÚNICA: edita només aquí
  router.md            regles sempre actives
  skills/dev-flow/     SKILL.md + references/ + templates/
  skills/bootstrap-docs/  documentació inicial (fa servir els templates de dev-flow)
  skills/comprehension-review/  revisió cega opcional abans de pujar
  evals/               casos de `claude plugin eval` + fixtures/
scripts/
  build.py             genera claude-code/ i kiro/ des de core/
  validate.py          valida els paquets generats
claude-code/           GENERAT: plugin de Claude Code
kiro/                  GENERAT: power de Kiro + steering
.claude-plugin/        GENERAT: marketplace de Claude Code
```

## Desenvolupament

No editis `claude-code/`, `kiro/` ni `.claude-plugin/` a mà. Després de tocar `core/` o `scripts/build.py`:

```
python3 scripts/build.py && python3 scripts/validate.py
```

En Windows, si `python3` obre la Microsoft Store, fes servir `python`.

`validate.py` comprova els manifests, el front matter de les skills, que els enllaços entre fitxers existeixin, que els paquets generats estiguin sincronitzats amb `core/` i que el hook imprimeixi el router. Només requereix Python 3 estàndard.

### Evals (Claude Code)

`core/evals/` conté casos per a `claude plugin eval`. `build.py` els copia a `claude-code/evals/` amb el projecte de mostra (`core/evals/fixtures/app.sh`). Mesuren:

- **Activació** en català, castellà i anglès: el router arriba al context, `dev-flow` s'activa amb funcionalitats, bugs, canvis trivials i refactors, `bootstrap-docs` s'activa amb *"Documenta el proyecto"*, i cap dels dos s'activa amb una pregunta.
- **Compleció del flux:** la funcionalitat s'atura al pla, *"salta't el pla"* encara fa la implementació, els tests i la guia, el bug acaba amb causa arrel i test de regressió, i el trivial es fa sense pla.
- **Marcador `Pattern:`:** el handler nou porta el marcador del patró documentat al fixture.

```
cd claude-code
claude plugin eval . --scaffold --trust-plugin --no-publish \
  --allow-tools Write Edit "Bash(node:*)" "Bash(npm:*)"
```

Cada execució és una crida real al model amb el teu compte. Per defecte cada cas es fa 3 vegades, amb plugin i sense, per veure'n l'efecte. Per a una passada ràpida: `--runs 1`, o un cas sol amb `--case <nom>`. Els resultats van a `claude-code/evals/results/`, que no es fa commit i que `build.py` esborra.

**Limitació a Windows (Claude Code 2.1.311):** només s'hi pot executar `router-loaded`. Els casos amb fixture fallen perquè l'eval passa el camí de l'script a bash amb barres invertides. Els que concedeixen Bash no arrenquen perquè no hi ha sandbox. Executa la suite a Linux o macOS (WSL inclòs) o a la CI.

Les instruccions de la skill estan escrites en anglès, perquè és l'idioma més fiable per als models. L'agent respon i escriu els documents en l'idioma del desenvolupador (català, castellà o anglès).

## Estat i limitacions

Versió 0.1.0: flux mínim extrem a extrem. Validat amb els validadors i el format oficial de cada eina (`claude plugin validate`).

Verificat a Claude Code amb una sessió real (`claude -p --plugin-dir ./claude-code`): la sortida del hook `SessionStart` arriba al context de l'agent, la skill apareix com `ai-dev-flow:dev-flow`, i *"Documenta el projecte"* activa `bootstrap-docs`, que s'atura a l'inventari. Amb una petició de funcionalitat i *"salta't el pla"*, l'agent fa el triatge com a funcionalitat, crea el pla, implementa reutilitzant el que hi ha, hi afegeix tests i lliura la guia de verificació.

Per provar el plugin sense els altres plugins que tinguis instal·lats: `claude -p --setting-sources project --plugin-dir ./claude-code`.

Queda per comprovar:

- **Kiro:** que el power s'activa amb les paraules clau declarades i que l'import des de carpeta accepta el `plugin.json`.
- **Kiro:** si la coincidència de paraules clau és literal o semàntica.

## Full de ruta

- [x] F1: flux integrat mínim per a Claude Code i Kiro
- [x] F2: directrius en profunditat (escala de reutilització i Clean Code)
- [x] F3: registre de patrons i `bootstrap-docs` (documentació inicial d'un projecte existent)
- [ ] F4: proves d'activació i de compleció del flux
- [ ] F5: pilot amb l'equip

## Crèdits

Les directrius de reutilització s'inspiren en les idees de [Ponytail](https://github.com/dietrichgebert/ponytail) (MIT) i en els principis de *Clean Code* de Robert C. Martin. Aquest projecte les reescriu com a directrius pròpies i no reutilitza el seu codi.

## Llicència

[MIT](LICENSE) © 2026 @josoriol
