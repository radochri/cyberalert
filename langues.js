/* Traductions de CyberAlert. Le français est la langue de base : un texte absent d'ici reste affiché en français.
   TX : français | anglais | néerlandais, une ligne par texte. BL : blocs HTML, repérés par data-t dans index.html. */
const LANGUE=(()=>{const ok=l=>/^(fr|nl|en)$/.test(l);let l=new URLSearchParams(location.search).get('lang');if(!ok(l))try{l=localStorage.getItem('cyberalertLangue')}catch(e){}return ok(l)?l:'fr'})();
const LOC={fr:'fr-BE',nl:'nl-BE',en:'en-GB'}[LANGUE],DEC=LANGUE==='en'?'.':',';
const TX=`
Internaute|Internet user|Internetgebruiker
Les deux|Both|Beide
Profil|Profile|Profiel
vue|view|weergave
vues|views|weergaven
Vue affichée|Displayed view|Weergave
Langue|Language|Taal
Alternance|Rotate|Afwisselen
Incidents BE|Incidents BE|Incidenten BE
Incidents ENO|Incidents NWE|Incidenten NWE
ENO = Europe du Nord-Ouest|NWE = North-West Europe|NWE = Noordwest-Europa
au Luxembourg|in Luxembourg|in Luxemburg
aux Pays-Bas|in the Netherlands|in Nederland
en Allemagne|in Germany|in Duitsland
au Royaume-Uni|in the United Kingdom|in het Verenigd Koninkrijk
Ransomwares au Luxembourg|Ransomware in Luxembourg|Ransomware in Luxemburg
Ransomwares aux Pays-Bas|Ransomware in the Netherlands|Ransomware in Nederland
Ransomwares en Allemagne|Ransomware in Germany|Ransomware in Duitsland
Ransomwares au Royaume-Uni|Ransomware in the United Kingdom|Ransomware in het Verenigd Koninkrijk
Pays-Bas|Netherlands|Nederland
Pays|Country|Land
France|France|Frankrijk
Secteurs|Sectors|Sectoren
Énergie|Energy|Energie
Allemagne|Germany|Duitsland
Royaume-Uni|United Kingdom|Verenigd Koninkrijk
Luxembourg|Luxembourg|Luxemburg
via un tiers|via suppliers|via derden
Types d'attaque|Attack types|Soorten aanvallen
Non confirmée|Not confirmed|Onbevestigd
Résumé (en anglais)|Summary|Samenvatting (Engels)
Aucune attaque de ce type|No such attack|Geen dergelijke aanval
Vol de données|Data breach|Datadiefstal
Fuite de données|Data leak|Datalek
Site dégradé|Defacement|Website beklad
Acte interne|Insider|Insider
Vie privée|Privacy|Privacy
Étatique|State-backed|Staatsactor
Industriel|Industrial|Industrieel
Jeux vidéo|Gaming|Gaming
Plusieurs secteurs|Several sectors|Meerdere sectoren
confirmés|confirmed|bevestigd
Par jour|By day|Per dag
Attaques passées par un prestataire|Attacks through a supplier|Aanvallen via een leverancier
Sécurité sociale|Social security no.|Sociale zekerheid
Ransomwares en France|Ransomware in France|Ransomware in Frankrijk
Pannes|Outages|Storingen
Échéances|End of life|Einddata
Veille|News|Nieuws
Fakenews|Fake news|Nepnieuws
Par mois|By month|Per maand
vérifications|fact checks|factchecks
Belgique : Faky (RTBF)|Belgium: Faky (RTBF)|België: Faky (RTBF)
France et monde : Les Surligneurs|France and world: Les Surligneurs|Frankrijk en wereld: Les Surligneurs
Chercher une rumeur, un nom, un sujet|Search in French: a rumour, a name, a topic|Zoek in het Frans: gerucht, naam, onderwerp
Chercher dans les vérifications|Search the fact checks|Zoek in de factchecks
Aucune vérification trouvée|No fact check found|Geen factcheck gevonden
ZATAZ (français)|ZATAZ (French)|ZATAZ (Frans)
SecurityWeek (anglais)|SecurityWeek (English)|SecurityWeek (Engels)
ITdaily (tech, Belgique)|ITdaily (tech, Belgium)|ITdaily (tech, België)
IT-Connect (informatique, français)|IT-Connect (IT, French)|IT-Connect (IT, Frans)
Boîte à outils|Toolbox|Gereedschapskist
Réseau et connexion|Network and connection|Netwerk en verbinding
adresse IP, VPN, fuites DNS|IP address, VPN, DNS leaks|IP-adres, VPN, DNS-lekken
débit et latence|speed and latency|snelheid en latentie
appareils exposés sur Internet|devices exposed on the internet|apparaten zichtbaar op internet
Domaines et messagerie|Domains and email|Domeinen en e-mail
configuration HTTPS|HTTPS configuration|HTTPS-configuratie
DNS, e-mail, listes noires|DNS, email, blocklists|DNS, e-mail, zwarte lijsten
sous-domaines exposés|exposed subdomains|zichtbare subdomeinen
normes web et e-mail|web and email standards|web- en e-mailstandaarden
décoder et analyser des données|decode and analyse data|gegevens decoderen en analyseren
Vulnérabilités et menaces|Vulnerabilities and threats|Kwetsbaarheden en dreigingen
registre officiel des CVE|official CVE registry|officieel CVE-register
revendications de rançongiciels, Belgique|ransomware claims, Belgium|ransomwareclaims, België
Ransomwares en Belgique|Ransomware in Belgium|Ransomware in België
Revendications de groupes criminels, non vérifiées.|Claims by criminal groups, not verified.|Claims van criminele groepen, niet geverifieerd.
Voir sur Ransomware.live|View on Ransomware.live|Bekijken op Ransomware.live
réseau mondial des CERT, CVSS et EPSS|global CERT network, CVSS and EPSS|wereldwijd CERT-netwerk, CVSS en EPSS
base américaine des vulnérabilités|US vulnerability database|Amerikaanse databank van lekken
alertes et avis français|French alerts and advisories|Franse waarschuwingen en adviezen
alertes et failles exploitées|alerts and exploited flaws|waarschuwingen en misbruikte lekken
techniques d'attaque|attack techniques|aanvalstechnieken
Systèmes et poste de travail|Systems and workstation|Systemen en werkstation
tests d'intrusion|penetration testing|penetratietests
système anonyme sur clé USB|anonymous system on USB stick|anoniem systeem op usb-stick
utilitaires Windows|Windows utilities|Windows-hulpprogramma's
test d'écran|screen test|schermtest
vérification des faits|fact-checking|factchecking
Belgique et Luxembourg|Belgium and Luxembourg|België en Luxemburg
Contenu généré par IA ?|AI-generated content?|Door AI gemaakt?
détecte textes, images et vidéos IA|detects AI text, images and video|herkent tekst, beeld en video van AI
Références belges|Belgian references|Belgische referenties
autorité nationale|national authority|nationale autoriteit
outils pour organisations|tools for organisations|tools voor organisaties
Page précédente|Previous page|Vorige pagina
Page suivante|Next page|Volgende pagina
Pause|Pause|Pauze
Reprendre|Resume|Hervatten
Filtres|Filters|Filters
Plein écran|Full screen|Volledig scherm
Utilisez F11|Use F11|Gebruik F11
Périmètre|Scope|Bereik
Tri|Sort|Sorteren
Rechercher|Search|Zoeken
Rechercher une organisation ou une donnée|Search for an organisation or data type|Een organisatie of gegeven zoeken
Rechercher un produit, une CVE ou un type|Search for a product, CVE or type|Een product, CVE of type zoeken
Rechercher un produit|Search for a product|Een product zoeken
Rechercher un nom ou un scénario|Search for a name or scenario|Een naam of scenario zoeken
Chargement des données…|Loading data…|Gegevens laden…
Données illisibles. Nouvel essai dans 10 minutes.|Data unavailable. Retrying in 10 minutes.|Gegevens onleesbaar. Nieuwe poging over 10 minuten.
Tout|All|Alles
Date|Date|Datum
Statut|Status|Status
Produit|Product|Product
Source|Source|Bron
Autre|Other|Andere
Par mois, org. belges|By month, Belgian|Per maand, Belgisch
Données critiques|Critical data|Kritieke gegevens
Secteurs, organisations belges|Sectors, Belgian organisations|Sectoren, Belgische organisaties
org. belges|Belgian org.|Belgische
Plus gros volumes annoncés (personnes)|Largest reported volumes (people)|Grootste gemelde aantallen (personen)
en 7 jours|in 7 days|in 7 dagen
en 30 jours|in 30 days|in 30 dagen
en 90 jours|in 90 days|in 90 dagen
incident|incident|incident
incidents|incidents|incidenten
derniers incidents|latest incidents|laatste incidenten
confirmés|confirmed|bevestigd
critiques|critical|kritiek
Organisation|Organisation|Organisatie
Secteur|Sector|Sector
Volume|Volume|Aantal
Données exposées|Exposed data|Gelekte gegevens
Aucun incident pour ces filtres|No incidents match these filters|Geen incidenten voor deze filters
Tous les secteurs|All sectors|Alle sectoren
Tous les statuts|All statuses|Alle statussen
Confirmée|Confirmed|Bevestigd
Revendiquée|Claimed|Opgeëist
Possible|Possible|Mogelijk
Perturbé|Disrupted|Verstoord
Sans fuite|No leak|Geen lek
Aucune fuite établie|No leak established|Geen lek vastgesteld
Toutes les sources|All sources|Alle bronnen
Source : FM CyberSecurity|Source: FM CyberSecurity|Bron: FM CyberSecurity
Registre tenu par une IA, résumés en anglais.|Register kept by an AI, from public sources.|Register bijgehouden door AI, samenvattingen in het Engels.
Voir sur FM CyberSecurity|View on FM CyberSecurity|Bekijken op FM CyberSecurity
Autre site de suivi|Another tracker|Andere opvolgsite
Attaques en France, pas toutes confirmées.|Attacks in France, not all confirmed.|Aanvallen in Frankrijk, niet allemaal bevestigd.
Voir sur Cyberattaque.org|View on Cyberattaque.org|Bekijken op Cyberattaque.org
Tourisme et loisirs|Travel and leisure|Toerisme, vrije tijd
Services|Services|Diensten
Associations|Associations|Verenigingen
Réservations|Bookings|Reservaties
Fichiers partagés|Shared files|Gedeelde bestanden
Contenu d'e-mails|E-mail content|Inhoud van e-mails
Formulaires de contact|Contact forms|Contactformulieren
Données professionnelles|Job details|Beroepsgegevens
Noms d'utilisateur|Usernames|Gebruikersnamen
Photos|Photos|Foto's
magasins|shops|winkels
formulaires|forms|formulieren
hôtels|hotels|hotels
Prestataire|Supplier|Leverancier
Plus récentes|Most recent|Meest recent
Plus de personnes|Most people|Meeste personen
Organisations belges|Belgian organisations|Belgische organisaties
Mentions|Mentions|Vermeldingen
Mention de la Belgique|Belgium mentioned|Vermelding van België
Inconnu|Unknown|Onbekend
Non précisé|Not specified|Niet vermeld
Non précisées|Not specified|Niet vermeld
Commerce|Retail|Handel
Secteur public|Public sector|Overheid
Finance|Finance|Financiën
Éducation|Education|Onderwijs
Industrie|Industry|Industrie
Technologie|Technology|Technologie
Télécom / Médias|Telecom / Media|Telecom / Media
Santé|Health|Gezondheid
Transport|Transport|Transport
Banque|Bank|Bank
Registre national|National register|Rijksregister
Carte d'identité|Identity card|Identiteitskaart
Mots de passe|Passwords|Wachtwoorden
pers.|people|pers.
personnes|people|personen
fichiers|files|bestanden
enregistrements|records|records
documents|documents|documenten
lignes de données|rows of data|gegevensrijen
établissements|institutions|instellingen
formulaires de contact|contact forms|contactformulieren
numéros de téléphone|phone numbers|telefoonnummers
adresses e-mail|email addresses|e-mailadressen
médias français|French media outlets|Franse media
fiches|records|fiches
profils|profiles|profielen
(francophones)|(French-speaking)|(Franstalig)
Nom|Name|Naam
Noms|Names|Namen
Prénom|First name|Voornaam
Prénoms|First names|Voornamen
Noms et prénoms|Full names|Namen en voornamen
Pseudos|Usernames|Gebruikersnamen
Adresse e-mail|Email address|E-mailadres
Adresses e-mail|Email addresses|E-mailadressen
Adresse e-mail professionnelle|Work email address|Zakelijk e-mailadres
Adresse postale|Postal address|Postadres
Adresses postales|Postal addresses|Postadressen
Adresses de domicile|Home addresses|Thuisadressen
Adresse de livraison|Delivery address|Leveringsadres
Adresses|Addresses|Adressen
Adresse IP|IP address|IP-adres
Code postal|Postcode|Postcode
Codes postaux|Postcodes|Postcodes
Localité|Town|Woonplaats
Téléphone|Phone|Telefoon
Numéro de téléphone|Phone number|Telefoonnummer
Numéros de téléphone|Phone numbers|Telefoonnummers
Coordonnées téléphoniques|Phone details|Telefoongegevens
Coordonnées personnelles|Personal contact details|Persoonlijke contactgegevens
Coordonnées professionnelles|Work contact details|Zakelijke contactgegevens
Coordonnées bancaires|Bank details|Bankgegevens
Date de naissance|Date of birth|Geboortedatum
Dates de naissance|Dates of birth|Geboortedata
Identité|Identity|Identiteit
Identités|Identities|Identiteiten
Données d'identification|Identification data|Identificatiegegevens
Données personnelles identifiantes|Personally identifiable data|Identificeerbare persoonsgegevens
Numéros d'identification|Identification numbers|Identificatienummers
Numéros de carte d'identité|Identity card numbers|Identiteitskaartnummers
Numéros de registre national|National register numbers|Rijksregisternummers
Numéros de registre national belge|Belgian national register numbers|Belgische rijksregisternummers
Numéro de sécurité sociale|Social security number|Socialezekerheidsnummer
Numéros de compte bancaire|Bank account numbers|Bankrekeningnummers
Numéros de comptes bancaires|Bank account numbers|Bankrekeningnummers
Numéros de comptes|Account numbers|Rekeningnummers
Numéro de carte de fidélité|Loyalty card number|Klantenkaartnummer
Numéro de client Lidl|Lidl customer number|Lidl-klantnummer
Numéros de client|Customer numbers|Klantnummers
Numéro de membre|Membership number|Lidnummer
Numéros de membre|Membership numbers|Lidnummers
Numéros de TVA|VAT numbers|Btw-nummers
Numéros individuels de licence|Individual licence numbers|Individuele licentienummers
Références clients internes|Internal customer references|Interne klantreferenties
Références de factures|Invoice references|Factuurreferenties
Références de commandes|Order references|Bestelreferenties
Factures|Invoices|Facturen
Factures et montants|Invoices and amounts|Facturen en bedragen
Avoirs|Credit notes|Creditnota's
Contrats|Contracts|Contracten
Documents|Documents|Documenten
Documents internes|Internal documents|Interne documenten
Noms de documents|Document names|Documentnamen
Noms des cabinets|Law firm names|Namen van kantoren
Noms des clients|Customer names|Namen van klanten
Noms d'entreprises|Company names|Bedrijfsnamen
Noms et références associés à des personnes|Names and references linked to people|Namen en referenties van personen
Entreprise|Business|Onderneming
Informations clients|Customer information|Klantinformatie
Informations fournisseurs|Supplier information|Leveranciersinformatie
Informations relatives aux commandes|Order information|Bestelinformatie
Informations de commande et de paiement|Order and payment information|Bestel- en betaalinformatie
Mode de paiement|Payment method|Betaalwijze
Produits achetés|Products purchased|Gekochte producten
Produits consultés|Products viewed|Bekeken producten
Paniers|Shopping baskets|Winkelmandjes
Historiques de recherche|Search history|Zoekgeschiedenis
Identifiants de session|Session identifiers|Sessie-ID's
Identifiants de campagnes publicitaires|Advertising campaign identifiers|ID's van reclamecampagnes
Montants des ventes|Sales amounts|Verkoopbedragen
Statistiques de vente|Sales statistics|Verkoopstatistieken
Parcours de navigation|Browsing history|Surfgedrag
Parcours de commande|Order history|Bestelverloop
Dates de séjour|Dates of stay|Verblijfsdata
Dates et horaires de visites|Visit dates and times|Data en uren van bezoeken
Rendez-vous|Appointments|Afspraken
Commentaires|Comments|Opmerkingen
Demandes de renseignements|Enquiries|Informatieaanvragen
Contenu des messages|Message content|Inhoud van berichten
Pièces jointes|Attachments|Bijlagen
Photo de profil|Profile photo|Profielfoto
Mots de passe hachés|Hashed passwords|Gehashte wachtwoorden
Données médicales et de santé|Medical and health data|Medische en gezondheidsgegevens
Certificat médical|Medical certificate|Medisch attest
Données de recherche scientifique|Scientific research data|Wetenschappelijke onderzoeksgegevens
Données pseudonymisées|Pseudonymised data|Gepseudonimiseerde gegevens
Matricules des clubs|Club registration numbers|Stamnummers van clubs
Catégorie sportive|Sports category|Sportcategorie
Classements|Rankings|Klassementen
Affiliation|Membership|Aansluiting
Licence|Licence|Licentie
Prix des licences|Licence prices|Licentieprijzen
Clubs de karaté de rattachement|Karate clubs|Karateclubs
Grades sportifs|Sports grades|Sportgraden
Club ou organisation d'appartenance|Club or organisation|Club of organisatie
CVE suivies par semaine|CVEs tracked per week|Gevolgde CVE's per week
Gravité sur 30 jours|Severity over 30 days|Ernst over 30 dagen
Produits les plus touchés (CVSS 7 et plus, 30 jours)|Most affected products (CVSS 7+, 30 days)|Meest getroffen producten (CVSS 7+, 30 dagen)
Alertes CERT-FR en cours|Current CERT-FR alerts|Lopende CERT-FR-waarschuwingen
exploitées, 7 jours|exploited, 7 days|misbruikt, 7 dagen
exploitées, 30 jours|exploited, 30 days|misbruikt, 30 dagen
critiques, 30 jours|critical, 30 days|kritiek, 30 dagen
alertes CERT-FR|CERT-FR alerts|CERT-FR-meldingen
Exploitée|Exploited|Misbruikt
Exploitées|Exploited|Misbruikt
Probable|Likely|Waarschijnlijk
Critique|Critical|Kritiek
Rançongiciel|Ransomware|Ransomware
Élevée|High|Hoog
Moyenne|Medium|Gemiddeld
Faible|Low|Laag
Sans score|No score|Geen score
Produits suivis|Tracked products|Gevolgde producten
Type de faille|Flaw type|Type lek
Par priorité|By priority|Op prioriteit
CVSS le plus élevé|Highest CVSS|Hoogste CVSS
EPSS le plus élevé|Highest EPSS|Hoogste EPSS
n.d.|n/a|n.b.
Aucune CVE pour ces filtres|No CVEs match these filters|Geen CVE's voor deze filters
Indisponibles pour le moment.|Currently unavailable.|Momenteel niet beschikbaar.
Aucune alerte en cours.|No current alerts.|Geen lopende waarschuwingen.
Exécution de code|Code execution|Code-uitvoering
Injection de commandes|Command injection|Commando-injectie
Injection SQL|SQL injection|SQL-injectie
Élévation de privilèges|Privilege escalation|Rechtenuitbreiding
Contournement d'accès|Access bypass|Omzeilen van toegang
Contournement de protection|Protection bypass|Omzeilen van beveiliging
Contrôle d'accès défaillant|Broken access control|Gebrekkige toegangscontrole
Corruption de mémoire|Memory corruption|Geheugencorruptie
Traversée de répertoire|Path traversal|Path traversal
Déni de service|Denial of service|Denial of service
Requête forgée côté serveur|Server-side request forgery|Server-side request forgery
Script intersites (XSS)|Cross-site scripting (XSS)|Cross-site scripting (XSS)
Fuite d'informations|Information disclosure|Informatielek
Services et accès|Services and access|Diensten en toegang
Grand public|Consumer services|Consumentendiensten
Opérationnel : état officiel. Joignable : accès testé depuis ce PC.|Operational: official status. Reachable: access tested from this PC.|Operationeel: officiële status. Bereikbaar: toegang getest vanaf deze pc.
Services professionnels, états officiels (barre : 24 dernières heures relevées par ce PC)|Business services, official status (bar: last 24 hours recorded by this PC)|Zakelijke diensten, officiële status (balk: laatste 24 uur gemeten door deze pc)
Première vérification en cours|First check in progress|Eerste controle bezig
perturbé|disrupted|verstoord
perturbés|disrupted|verstoord
panne majeure|major outage|grote storing
pannes majeures|major outages|grote storingen
sans incident|no incident|zonder incident
source muette|silent source|bron zonder antwoord
sources muettes|silent sources|bronnen zonder antwoord
Opérationnel|Operational|Operationeel
Perturbé|Disrupted|Verstoord
Panne majeure|Major outage|Grote storing
Joignable|Reachable|Bereikbaar
Injoignable|Unreachable|Onbereikbaar
Lent|Slow|Traag
Bloqué ici ?|Blocked here?|Geblokkeerd?
Source injoignable|Source unreachable|Bron onbereikbaar
Connectivité|Connectivity|Connectiviteit
Normal|Normal|Normaal
Connexion Entra|Entra sign-in|Entra-aanmelding
Portail Azure|Azure portal|Azure-portal
Centre admin|Admin centre|Beheercentrum
Wikipédia|Wikipedia|Wikipedia
Prochain Patch Tuesday (Microsoft)|Next Patch Tuesday (Microsoft)|Volgende Patch Tuesday (Microsoft)
Fins à venir par mois|Upcoming per month|Komende per maand
Hors support par famille|Unsupported by family|Zonder support per groep
Microsoft : prochaines fins de support|Microsoft: next end-of-support dates|Microsoft: volgende einddata support
Microsoft : récemment hors support|Microsoft: recently out of support|Microsoft: onlangs zonder support
sous 30 jours|within 30 days|binnen 30 dagen
sous 90 jours|within 90 days|binnen 90 dagen
sous 12 mois|within 12 months|binnen 12 maanden
hors support, 12 mois|unsupported, 12 months|zonder support, 12 maanden
À venir|Upcoming|Komend
Hors support|Unsupported|Zonder support
Toutes les familles|All families|Alle groepen
Famille|Family|Groep
Fin|End|Einde
Échéance|Due|Termijn
Support prolongé|Extended support|Verlengde support
Aucun connu|None known|Geen bekend
Aucun produit suivi.|No tracked products.|Geen gevolgde producten.
échéance|date|einddatum
échéances|dates|einddata
Aucune échéance pour ces filtres|No dates match these filters|Geen einddata voor deze filters
Aujourd'hui|Today|Vandaag
Sauvegarde|Backup|Back-up
Mobiles|Mobile|Mobiel
Bases de données|Databases|Databases
Développement|Development|Ontwikkeling
Virtualisation|Virtualisation|Virtualisatie
Réseau|Network|Netwerk
Postes|Workstations|Werkstations
Serveurs|Servers|Servers
Les bons réflexes|Good habits|Goede reflexen
Ne cliquez pas : ouvrez vous-même le site ou l'application officielle.|Do not click: open the official website or app yourself.|Klik niet: open zelf de officiële website of app.
Ne donnez jamais un code PIN et refusez toute demande itsme imprévue.|Never give out a PIN and refuse any unexpected itsme request.|Geef nooit een pincode door en weiger elke onverwachte itsme-aanvraag.
Au moindre doute au téléphone, raccrochez et rappelez le numéro officiel.|If in doubt on the phone, hang up and call the official number.|Twijfelt u aan de telefoon? Haak in en bel het officiële nummer.
Signaler ou réagir|Report or react|Melden of reageren
Message reçu au travail : prévenez aussi le service informatique|Message received at work: also tell your IT department|Bericht op het werk ontvangen: verwittig ook de IT-dienst
Canaux utilisés|Channels used|Gebruikte kanalen
Thèmes|Themes|Thema's
campagne|campaign|campagne
campagnes|campaigns|campagnes
dernières campagnes|latest campaigns|laatste campagnes
Tous les canaux|All channels|Alle kanalen
Canal|Channel|Kanaal
Aucune campagne pour ces filtres|No campaigns match these filters|Geen campagnes voor deze filters
Signalée|Reported|Gemeld
Nom utilisé|Name used|Gebruikte naam
Scénario|Scenario|Scenario
Appels et mots de passe|Calls and passwords|Oproepen en wachtwoorden
E-mail|Email|E-mail
E-mail et SMS|Email and SMS|E-mail en sms
SMS|SMS|Sms
Site web|Website|Website
Identité numérique|Digital identity|Digitale identiteit
Livraison|Delivery|Levering
Police et justice|Police and justice|Politie en justitie
Réseaux sociaux|Social media|Sociale media
Service public|Public service|Overheidsdienst
Voyage|Travel|Reizen
Police fédérale|Federal Police|Federale Politie
Police locale|Local police|Lokale politie
Mutualités|Health insurance funds|Ziekenfondsen
Banques|Banks|Banken
Police|Police|Politie
Amendes routières|Traffic fines|Verkeersboetes
Offres d'investissement|Investment offers|Beleggingsaanbiedingen
Offres d'emploi|Job offers|Jobaanbiedingen
Boutiques en ligne|Online shops|Webshops
Fournisseurs d'énergie|Energy suppliers|Energieleveranciers
Bornes et parkings|Charging points and car parks|Laadpalen en parkings
SPF Économie|FPS Economy|FOD Economie
SPF Justice|FPS Justice|FOD Justitie
ONSS|NSSO|RSZ
SNCB|SNCB/NMBS|NMBS
QR code|QR code|QR-code
Banques et opérateurs télécom|Banks and telecom operators|Banken en telecomoperatoren
Boutiques de climatiseurs|Air conditioner shops|Webshops voor airco's
Concours de vote|Voting contests|Stemwedstrijden
Fournisseurs|Suppliers|Leveranciers
Hôtels|Hotels|Hotels
Restaurants (réveillon)|Restaurants (New Year's Eve)|Restaurants (oudejaarsavond)
Just-on-web (SPF Justice)|Just-on-web (FPS Justice)|Just-on-web (FOD Justitie)
Police de Liège|Liège police|Politie Luik
Police ou banque|Police or bank|Politie of bank
SPF Finances|FPS Finance|FOD Financiën
SPF Finances (Belgique)|FPS Finance (Belgium)|FOD Financiën (België)
SPF Finances et e-Box|FPS Finance and e-Box|FOD Financiën en e-Box
Services de livraison|Delivery services|Pakjesdiensten
Société de recouvrement|Debt collection agency|Incassobureau
Vendeurs de pellets et de bois|Pellet and firewood sellers|Verkopers van pellets en hout
Votre direction|Your management|Uw directie
Application à installer, carte contre le téléphone|App to install, card held against the phone|App installeren, kaart tegen de telefoon
Compte bloqué ou remboursement à confirmer|Blocked account or refund to confirm|Geblokkeerde account of terugbetaling te bevestigen
Facture au numéro de compte modifié|Invoice with altered account number|Factuur met gewijzigd rekeningnummer
Fausse demande sur une vraie réservation|Fake request about a real booking|Valse vraag over een echte boeking
Fausse réduction sur une amende routière|Fake discount on a traffic fine|Valse korting op een verkeersboete
Fausses offres de chauffage|Fake heating offers|Valse aanbiedingen voor verwarming
Faux agent qui se présente ensuite à domicile|Fake officer who then comes to your home|Valse agent die daarna aan huis komt
Faux avertissement-extrait de rôle|Fake tax assessment notice|Vals aanslagbiljet
Faux climatiseurs à prix cassé|Fake air conditioners at knock-down prices|Valse airco's tegen spotprijzen
Faux contrôle bancaire après la cyberattaque|Fake bank check after the cyberattack|Valse bankcontrole na de cyberaanval
Faux message de colis en attente|Fake message about a waiting parcel|Vals bericht over een wachtend pakje
Faux policier, prétexte de prévention des vols|Fake police officer, burglary prevention pretext|Valse politieagent, zogezegd diefstalpreventie
Faux remboursement, adresse crédible|Fake refund, credible address|Valse terugbetaling, geloofwaardig adres
Faux remboursement, vise la banque et itsme|Fake refund, targets bank and itsme|Valse terugbetaling, mikt op bank en itsme
Faux service antifraude : raccrocher|Fake anti-fraud service: hang up|Valse antifraudedienst: haak in
Faux vote pour un concours|Fake vote for a contest|Valse stem voor een wedstrijd
Menace de saisie pour une fausse dette|Threat of seizure over a fake debt|Dreiging met beslag voor een valse schuld
Messages frauduleux après une possible fuite|Fraudulent messages after a possible breach|Frauduleuze berichten na een mogelijk lek
Voix imitée par IA, virement urgent|AI-cloned voice, urgent transfer|Stem nagebootst met AI, dringende overschrijving
Appels frauduleux en Belgique|Fraudulent calls in Belgium|Frauduleuze oproepen in België
Les chiffres, 1er semestre 2026|The figures, first half of 2026|De cijfers, eerste helft van 2026
Les scénarios|The scenarios|De scenario's
Faux policier|Fake police officer|Valse politieagent
Il parle de vol ou de piratage, puis envoie un « collègue » chez vous.|He mentions theft or hacking, then sends a “colleague” to your home.|Hij praat over diefstal of hacking en stuurt dan een ‘collega’ naar u thuis.
Fausse banque ou Card Stop|Fake bank or Card Stop|Valse bank of Card Stop
Il veut bloquer une transaction et demande un code ou votre carte.|He wants to block a transaction and asks for a code or your card.|Hij wil een transactie blokkeren en vraagt een code of uw kaart.
Faux itsme|Fake itsme|Valse itsme
Il vous fait valider une demande que vous n'avez pas lancée.|He gets you to approve a request you did not make.|Hij laat u een aanvraag goedkeuren die u niet zelf deed.
Appel manqué étranger|Missed foreign call|Gemiste buitenlandse oproep
Une seule sonnerie, pour vous faire rappeler un numéro coûteux.|A single ring, to make you call back an expensive number.|Eén keer rinkelen, zodat u een duur nummer terugbelt.
Bon à savoir|Good to know|Goed om te weten
Un numéro belge affiché ne prouve rien : il peut être usurpé.|A displayed Belgian number proves nothing: it can be spoofed.|Een getoond Belgisch nummer bewijst niets: het kan vervalst zijn.
Se protéger|Protect yourself|Bescherm uzelf
Raccrochez, puis rappelez le numéro officiel que vous connaissez.|Hang up, then call the official number you know.|Haak in en bel daarna het officiële nummer dat u kent.
Protéger vos comptes|Protect your accounts|Bescherm uw accounts`;
const FB='<a href="https://frenchbreaches.com/?q=Belgique" target="_blank" rel="noopener">FrenchBreaches</a>',EOL='<a href="https://endoflife.date/" target="_blank" rel="noopener">endoflife.date</a>',PP='<a href="https://proton.me/pass" target="_blank" rel="noopener">Proton Pass</a>',ETAT=t=>`<a href="https://status.cloud.microsoft/" target="_blank" rel="noopener">${t}</a>`;
const BL={
k:[`False information and claims, fact-checked. Articles from <a href="https://www.rtbf.be/archive/faky-fact-checking" target="_blank" rel="noopener">Faky (RTBF)</a> and <a href="https://lessurligneurs.eu/" target="_blank" rel="noopener">Les Surligneurs</a>, in French. Checked on <span id="k-maj">…</span>. Red date: less than 7 days old. Next update expected around <span data-n="k">…</span>. Click a headline to open the article.`,
`Valse informatie en beweringen, gecontroleerd. Artikels van <a href="https://www.rtbf.be/archive/faky-fact-checking" target="_blank" rel="noopener">Faky (RTBF)</a> en <a href="https://lessurligneurs.eu/" target="_blank" rel="noopener">Les Surligneurs</a>, in het Frans. Gecontroleerd op <span id="k-maj">…</span>. Datum in het rood: minder dan 7 dagen oud. Volgende update verwacht rond <span data-n="k">…</span>. Klik op een titel om het artikel te openen.`],
k3:[`<h2>Check a claim with AI</h2><ul><li><a href="https://www.genspark.ai/fr/tools/ai-fact-checker" target="_blank" rel="noopener">Genspark</a> <span>sign-in required</span></li><li><a href="https://manus.im/fr/playbook/fact-checker" target="_blank" rel="noopener">Manus</a> <span>with sources</span></li><li><a href="https://www.newsguard.ai/" target="_blank" rel="noopener">NewsGuard AI</a> <span>vetted sources</span></li></ul><p>AI can be wrong: always open the sources it cites. Do not paste any personal data.</p>`,
`<h2>Een bewering controleren met AI</h2><ul><li><a href="https://www.genspark.ai/fr/tools/ai-fact-checker" target="_blank" rel="noopener">Genspark</a> <span>aanmelden vereist</span></li><li><a href="https://manus.im/fr/playbook/fact-checker" target="_blank" rel="noopener">Manus</a> <span>met bronnen</span></li><li><a href="https://www.newsguard.ai/" target="_blank" rel="noopener">NewsGuard AI</a> <span>gecontroleerde bronnen</span></li></ul><p>AI kan zich vergissen: open altijd de vermelde bronnen. Plak er geen persoonsgegevens in.</p>`],
k2:[`<div class="fb"><h2>Reference sites</h2><ul><li><a href="https://www.rtbf.be/archive/faky-fact-checking" target="_blank" rel="noopener">Faky</a> <span>RTBF, in French</span></li><li><a href="https://decheckers.be/" target="_blank" rel="noopener">deCheckers</a> <span>Flemish media, AFP and RTBF, in Dutch</span></li><li><a href="https://belux.edmo.eu/fr/" target="_blank" rel="noopener">EDMO Belux</a> <span>observatory for Belgium and Luxembourg</span></li><li><a href="https://factuel.afp.com/" target="_blank" rel="noopener">AFP Factuel</a> <span>fact checks by Agence France-Presse, in French</span></li></ul></div><div class="fb"><h2>Before you share</h2><ul><li><b>Who?</b> Look for the author and the original source.</li><li><b>When?</b> Old images often resurface out of context.</li><li><b>Elsewhere?</b> Important facts are reported by several recognised media.</li><li><b>Real image?</b> It may be misused, edited or AI-generated.</li><li><b>Anger, fear, urgency?</b> Wait before sharing.</li></ul></div><div class="fb"><h2>Check it yourself</h2><ul><li><a href="https://tineye.com/" target="_blank" rel="noopener">TinEye</a> <span>find where an image comes from</span></li><li><a href="https://images.google.com/" target="_blank" rel="noopener">Google Images</a> <span>search by image</span></li><li><a href="https://www.pangram.com/fr" target="_blank" rel="noopener">Pangram</a> <span>a hint of AI-generated content, not proof</span></li></ul></div>`,
`<div class="fb"><h2>Referentiesites</h2><ul><li><a href="https://www.rtbf.be/archive/faky-fact-checking" target="_blank" rel="noopener">Faky</a> <span>RTBF, in het Frans</span></li><li><a href="https://decheckers.be/" target="_blank" rel="noopener">deCheckers</a> <span>Vlaamse media, AFP en RTBF, in het Nederlands</span></li><li><a href="https://belux.edmo.eu/fr/" target="_blank" rel="noopener">EDMO Belux</a> <span>observatorium voor België en Luxemburg</span></li><li><a href="https://factuel.afp.com/" target="_blank" rel="noopener">AFP Factuel</a> <span>factchecks van Agence France-Presse, in het Frans</span></li></ul></div><div class="fb"><h2>Voor u deelt</h2><ul><li><b>Wie?</b> Zoek de auteur en de oorspronkelijke bron.</li><li><b>Wanneer?</b> Oude beelden duiken vaak op zonder context.</li><li><b>Elders?</b> Belangrijk nieuws staat in meerdere erkende media.</li><li><b>Echt beeld?</b> Het kan misbruikt, bewerkt of door AI gemaakt zijn.</li><li><b>Woede, angst, haast?</b> Wacht met delen.</li></ul></div><div class="fb"><h2>Zelf controleren</h2><ul><li><a href="https://tineye.com/" target="_blank" rel="noopener">TinEye</a> <span>de herkomst van een beeld vinden</span></li><li><a href="https://images.google.com/" target="_blank" rel="noopener">Google Images</a> <span>zoeken op beeld</span></li><li><a href="https://www.pangram.com/fr" target="_blank" rel="noopener">Pangram</a> <span>aanwijzing voor AI-inhoud, geen bewijs</span></li></ul></div>`],
n:[`Cyber and tech news. Sources: <a href="https://itdaily.com/" target="_blank" rel="noopener">ITdaily</a>, <a href="https://www.it-connect.fr/" target="_blank" rel="noopener">IT-Connect</a>, <a href="https://www.zataz.com/" target="_blank" rel="noopener">ZATAZ</a> and <a href="https://www.securityweek.com/" target="_blank" rel="noopener">SecurityWeek</a>. Checked on <span id="n-maj">…</span>. Red time: less than 24 hours old. Next update expected around <span data-n="n">…</span>. Click a headline or name to open it.`,
`Cyber- en technieuws. Bronnen: <a href="https://itdaily.be/" target="_blank" rel="noopener">ITdaily</a>, <a href="https://www.it-connect.fr/" target="_blank" rel="noopener">IT-Connect</a>, <a href="https://www.zataz.com/" target="_blank" rel="noopener">ZATAZ</a> en <a href="https://www.securityweek.com/" target="_blank" rel="noopener">SecurityWeek</a>. Gecontroleerd op <span id="n-maj">…</span>. Tijd in het rood: minder dan 24 uur oud. Volgende update verwacht rond <span data-n="n">…</span>. Klik op een titel of naam om te openen.`],
x:[`Cyberattacks made public <span id="x-ou">…</span>, last 12 months. Data licensed under <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>, sectors and types translated. Checked on <span id="x-maj">…</span>. Red date: less than 3 days old. Next update expected around <span data-n="x">…</span>. Click a name to open the original article.`,
`Bekendgemaakte cyberaanvallen <span id="x-ou">…</span>, laatste 12 maanden. Gegevens onder licentie <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>, sectoren en types vertaald. Gecontroleerd op <span id="x-maj">…</span>. Datum in het rood: minder dan 3 dagen oud. Volgende update verwacht rond <span data-n="x">…</span>. Klik op een naam om het oorspronkelijke artikel te openen.`],
r:[`Cyberattacks and data breaches in France, last 12 months. Sources: <a href="https://frenchbreaches.com/" target="_blank" rel="noopener">FrenchBreaches</a> and <a href="https://bonjourlafuite.eu.org/" target="_blank" rel="noopener">Bonjour la fuite</a>. Checked on <span id="r-maj">…</span>. Red date: today. Next update expected around <span data-n="r">…</span>. Click a name to open its documentation.`,
`Cyberaanvallen en datalekken in Frankrijk, laatste 12 maanden. Bronnen: <a href="https://frenchbreaches.com/" target="_blank" rel="noopener">FrenchBreaches</a> en <a href="https://bonjourlafuite.eu.org/" target="_blank" rel="noopener">Bonjour la fuite</a>. Gecontroleerd op <span id="r-maj">…</span>. Datum in het rood: vandaag. Volgende update verwacht rond <span data-n="r">…</span>. Klik op een naam om de documentatie te openen.`],
f:[`Data breaches and disrupted services in Belgium. Sources: ${FB} and <a href="https://jasperbernaers.com/belgium-breach-tracker/" target="_blank" rel="noopener">Belgium Breach Tracker</a> (Tracker BE). Checked on <span id="maj">…</span>. Red date: less than 3 days old. Next update expected around <span data-n="f">…</span>. Click a name to open its documentation.`,
`Datalekken en verstoorde diensten in België. Bronnen: ${FB} en <a href="https://jasperbernaers.com/belgium-breach-tracker/" target="_blank" rel="noopener">Belgium Breach Tracker</a> (Tracker BE). Gecontroleerd op <span id="maj">…</span>. Datum in het rood: minder dan 3 dagen oud. Volgende update verwacht rond <span data-n="f">…</span>. Klik op een naam om de documentatie te openen.`],
c:[`Vulnerabilities (CVEs) to handle first. Sources: NVD, CISA KEV, EPSS and CERT-FR. Checked on <span id="c-maj">…</span>. Red date: less than 3 days old. Next update expected around <span data-n="c">…</span>. Click a name to open its documentation.`,
`Kwetsbaarheden (CVE's) met prioriteit. Bronnen: NVD, CISA KEV, EPSS en CERT-FR. Gecontroleerd op <span id="c-maj">…</span>. Datum in het rood: minder dan 3 dagen oud. Volgende update verwacht rond <span data-n="c">…</span>. Klik op een naam om de documentatie te openen.`],
cn:[`<b>Exploited</b>: added to the CISA KEV catalogue in the last 30 days, all products (date added). <b>Likely</b>: EPSS of 10% or more. <b>Critical</b>: CVSS of 9 or more, published in the last 14 days. These two statuses cover <span id="c-np"></span> products common in businesses. A product being listed does not prove that your version is affected.`,
`<b>Misbruikt</b>: de laatste 30 dagen toegevoegd aan de CISA KEV-catalogus, alle producten (datum van toevoeging). <b>Waarschijnlijk</b>: EPSS van 10 % of meer. <b>Kritiek</b>: CVSS van 9 of meer, de laatste 14 dagen gepubliceerd. Deze twee statussen gelden voor <span id="c-np"></span> gangbare bedrijfsproducten. Een vermeld product bewijst niet dat uw versie getroffen is.`],
p:[`Live outages, sources: official vendor status pages and access tested from this PC. <span id="p-t">First check in progress</span>. Click a service with an official status to open its page.`,
`Storingen live, bronnen: officiële statuspagina's en toegang getest vanaf deze pc. <span id="p-t">Eerste controle bezig</span>. Klik op een dienst met officiële status om de pagina te openen.`],
pb:[`Internet in Belgium (<a href="https://geocables.com/outages/be" target="_blank" rel="noopener">GeoCables</a>)`,`Internet in België (<a href="https://geocables.com/outages/be" target="_blank" rel="noopener">GeoCables</a>)`],
pm:[`Microsoft, access tested from this PC (${ETAT('official status')})`,`Microsoft, toegang getest vanaf deze pc (${ETAT('officiële status')})`],
e:[`End of support: last 12 and next 12 months. Source: ${EOL}. Checked on <span id="e-maj">…</span>. Next update expected around <span data-n="e">…</span>. Click a name to open its documentation.`,
`Einde support: vorige 12 en volgende 12 maanden. Bron: ${EOL}. Gecontroleerd op <span id="e-maj">…</span>. Volgende update verwacht rond <span data-n="e">…</span>. Klik op een naam om de documentatie te openen.`],
en:[`Selection of <span id="e-np"></span> products common in businesses, not an inventory of your own equipment. “Extended support”: a separate programme, often paid (ESU at Microsoft).`,
`Selectie van <span id="e-np"></span> gangbare bedrijfsproducten, geen inventaris van uw eigen toestellen. ‘Verlengde support’: een apart programma, vaak betalend (ESU bij Microsoft).`],
h3:[`<h2>Identity and privacy</h2><ul><li><a href="https://haveibeenpwned.com/" target="_blank" rel="noopener">Have I Been Pwned</a> <span>breaches</span></li><li><a href="https://filigrane.beta.gouv.fr/" target="_blank" rel="noopener">Filigrane Facile</a> <span>documents</span></li><li><a href="https://tempmail.net/" target="_blank" rel="noopener">TempMail</a> <span>temp e-mail</span></li><li><a href="https://www.fakenamegenerator.com/" target="_blank" rel="noopener">Fake Name Generator</a> <span>fake name</span></li></ul>`,
`<h2>Identiteit en privacy</h2><ul><li><a href="https://haveibeenpwned.com/" target="_blank" rel="noopener">Have I Been Pwned</a> <span>lekken</span></li><li><a href="https://filigrane.beta.gouv.fr/" target="_blank" rel="noopener">Filigrane Facile</a> <span>documenten</span></li><li><a href="https://tempmail.net/" target="_blank" rel="noopener">TempMail</a> <span>wegwerpmail</span></li><li><a href="https://www.fakenamegenerator.com/" target="_blank" rel="noopener">Fake Name Generator</a> <span>valse naam</span></li></ul>`],
h2:[`<h2>Check a link or a file</h2><ul><li><a href="https://www.virustotal.com/" target="_blank" rel="noopener">VirusTotal</a> <span>link or file</span></li><li><a href="https://urlscan.io/" target="_blank" rel="noopener">urlscan.io</a> <span>suspicious link</span></li><li><a href="https://www.scamadviser.com/fr" target="_blank" rel="noopener">ScamAdviser</a> <span>dubious site</span></li><li><a href="https://www.nomoreransom.org/fr/index.html" target="_blank" rel="noopener">No More Ransom</a> <span>ransomware</span></li></ul><p>What you submit may be visible to others: no confidential documents or personal links.</p>`,
`<h2>Een link of bestand controleren</h2><ul><li><a href="https://www.virustotal.com/" target="_blank" rel="noopener">VirusTotal</a> <span>link of bestand</span></li><li><a href="https://urlscan.io/" target="_blank" rel="noopener">urlscan.io</a> <span>verdachte link</span></li><li><a href="https://www.scamadviser.com/fr" target="_blank" rel="noopener">ScamAdviser</a> <span>twijfelachtige site</span></li><li><a href="https://www.nomoreransom.org/fr/index.html" target="_blank" rel="noopener">No More Ransom</a> <span>ransomware</span></li></ul><p>Wat u indient, kan zichtbaar zijn voor anderen: geen vertrouwelijke documenten of persoonlijke links.</p>`],
h:[`Phishing and fake messages reported in Belgium. Sources: Safeonweb, police and press. Checked on <span id="h-maj">…</span>. Red date: less than 7 days old. Next update expected around <span data-n="h">…</span>. Click a name to open its documentation.`,
`Phishing en valse berichten gemeld in België. Bronnen: Safeonweb, politie en pers. Gecontroleerd op <span id="h-maj">…</span>. Datum in het rood: minder dan 7 dagen oud. Volgende update verwacht rond <span data-n="h">…</span>. Klik op een naam om de documentatie te openen.`],
s1:[`Suspicious message: <b>suspicious@safeonweb.be</b>`,`Verdacht bericht: <b>verdacht@safeonweb.be</b>`],
s2:[`Other online fraud: <b>fraud.safeonweb.be</b>`,`Andere onlinefraude: <b>fraud.safeonweb.be</b>`],
s3:[`Bank details given away: your bank and Card Stop, <b>078 170 170</b>`,`Bankgegevens doorgegeven: uw bank en Card Stop, <b>078 170 170</b>`],
g1:[`<b>103 million</b> fraudulent calls blocked or anonymised`,`<b>103 miljoen</b> frauduleuze oproepen geblokkeerd of geanonimiseerd`],
g2:[`<b>Over 70%</b> displayed a spoofed Belgian number`,`<b>Meer dan 70 %</b> toonde een vervalst Belgisch nummer`],
g3:[`<b>7.2 million</b> fraudulent text messages intercepted`,`<b>7,2 miljoen</b> frauduleuze sms'en onderschept`],
g4:[`Source: <a href="https://bipt.be/consumers/telephone-internet-tv/telecommunications-fraud" target="_blank" rel="noopener">BIPT</a>, September 2026`,`Bron: <a href="https://www.bipt.be/" target="_blank" rel="noopener">BIPT</a>, september 2026`],
b1:[`<b>070</b>, <b>078</b> and <b>0800</b> numbers are for receiving calls. If one calls you, hang up.`,`<b>070</b>-, <b>078</b>- en <b>0800</b>-nummers dienen om oproepen te ontvangen. Belt zo'n nummer u op? Haak in.`],
s4:[`Belgian identity card or passport lost or stolen: block it with DOC STOP, <b style="white-space:nowrap">00800 2123 2123</b> (free, 24/7, docstop.be).`,`Belgische identiteitskaart of paspoort verloren of gestolen: blokkeer via DOC STOP, <b style="white-space:nowrap">00800 2123 2123</b> (gratis, 24 u./24, docstop.be).`],
q1:[`Filter calls: <b>Orange Téléphone</b> (free for Orange customers) or your phone's own filter.`,`Filter oproepen: <b>Orange Téléphone</b> (gratis voor Orange-klanten) of de filter van uw telefoon.`],
q2:[`Telemarketing: register on <b>dncm.be</b> (“Do Not Call Me”).`,`Telemarketing: schrijf u in op <b>dncm.be</b> (‘Bel me niet meer’).`],
q3:[`Report the scam on <b>fraud.safeonweb.be</b>.`,`Meld de oplichting op <b>fraud.safeonweb.be</b>.`],
m:[`To protect your accounts, use a <b>unique password for each site</b> with a dedicated manager such as ${PP} (or other reliable alternatives such as Bitwarden, 1Password or Dashlane) or your web browser's built-in vault. Whichever option you choose, always lock your devices with a code or biometrics and turn on <b>two-factor authentication (2FA)</b> for your mailbox and your password manager.`,
`Bescherm uw accounts met een <b>uniek wachtwoord per site</b>, via een wachtwoordbeheerder zoals ${PP} (of andere betrouwbare alternatieven zoals Bitwarden, 1Password of Dashlane) of via de ingebouwde kluis van uw webbrowser. Welke optie u ook kiest: vergrendel uw toestellen altijd met een code of biometrie en activeer <b>tweestapsverificatie (2FA)</b> voor uw mailbox en uw wachtwoordbeheerder.`]};
/* Moteur : traduit les textes affichés, y compris ceux ajoutés ensuite par les vues. */
const tr=(()=>{
if(LANGUE==='fr')return s=>s;
const k=LANGUE==='en'?0:1,D=new Map(TX.trim().split('\n').map(l=>{const [f,...x]=l.split('|');return[f,x[k]]}));
const J=(n,s,p)=>n+' '+(n==='1'?s:p);
const ET=[' and ',' en '][k],PR=[[/ Entreprise\b/g,' Enterprise'],[/Éducation/g,'Education'],[/ Famille /g,' Home '],[/canal annuel/,['annual channel','jaarlijks kanaal'][k]],[/ et /g,ET]];
const R=[
[/^(Windows|Microsoft|PowerShell|SharePoint|macOS|Surface|Office|SQL Server|Fortinet|Cisco|Mitel) .*( et |Entreprise|canal annuel)/,m=>PR.reduce((s,[a,b])=>s.replace(a,b),m.input)],
[/^(\d\d\/\d\d\/\d{4}) à (\d\d:\d\d)$/,m=>m[1]+[' at ',' om '][k]+m[2]],
[/^Vérifié à (.+)\. Prochaine mise à jour vers (.+)$/,m=>[`Checked at ${m[1]}. Next update around ${m[2]}`,`Gecontroleerd om ${m[1]}. Volgende update rond ${m[2]}`][k]],
[/^Dans (\d+) jours?$/,m=>k?'Over '+J(m[1],'dag','dagen'):'In '+J(m[1],'day','days')],
[/^Depuis (\d+) jours?$/,m=>k?'Sinds '+J(m[1],'dag','dagen'):J(m[1],'day','days')+' ago'],
[/^Jusqu'au (.+)$/,m=>['Until ','Tot '][k]+m[1]],
[/^Belgique : (.+)$/,m=>['Belgium: ','België: '][k]+t(m[1])],
[/^Anomalie : (.+)$/,m=>['Anomaly: ','Afwijking: '][k]+m[1]],
[/^((?:E-mail|SMS|WhatsApp|Téléphone|Site web|QR code|Réseaux sociaux)) et (E-mail|SMS|WhatsApp|Téléphone|Site web|QR code|Réseaux sociaux)$/,m=>t(m[1])+ET+t(m[2])],
[/^page (\d+\/\d+)$/,m=>['page ','pagina '][k]+m[1]],
[/^([\d\s.,]+) CVE$/,m=>m[1]+[' CVEs'," CVE's"][k]],
[/^(.+) \((\d+)\)$/,m=>D.has(m[1])?D.get(m[1])+' ('+m[2]+')':undefined],
[/^(\d[\d\s.,]*) (\D.*)$/,m=>D.has(m[2])?m[1]+' '+D.get(m[2]):undefined]];
const t=s=>{const c=s.trim().replace(/[\s\u00a0]+/g,' ');if(!c)return s;
 let r=D.get(c);
 if(r===undefined)for(const [x,f] of R){const m=c.match(x);if(m&&(r=f(m))!==undefined)break}
 if(r===undefined&&c.includes(','))return s.split(/(, ?)/).map((p,i)=>i%2?p:t(p)).join('');
 return r===undefined||r===c?s:s.match(/^\s*/)[0]+r+s.match(/\s*$/)[0]};
const attrs=['title','aria-label','placeholder'];
const noeud=n=>{if((n.nodeType===1?n:n.parentElement)?.closest('[data-brut]'))return;if(n.nodeType===3){const v=t(n.data);if(v!==n.data)n.data=v;return}
 if(n.nodeType!==1||/^(SCRIPT|STYLE)$/.test(n.tagName))return;
 for(const a of attrs)if(n.hasAttribute(a)){const o=n.getAttribute(a),v=t(o);if(v!==o)n.setAttribute(a,v)}
 n.childNodes.forEach(noeud)};
document.documentElement.lang=LANGUE;
{const d={nl:"CyberAlert.be: phishing, datalekken en CVE's in België",en:"CyberAlert.be: phishing, data breaches and CVEs in Belgium"}[LANGUE];if(d)document.title=d}
{const d={nl:"Lopende phishing en oplichting in België, datalekken, storingen, misbruikte CVE-kwetsbaarheden en einde van ondersteuning. Gratis, dagelijks bijgewerkt.",en:"Current phishing and scams in Belgium, data breaches, outages, exploited CVE vulnerabilities and end-of-support dates. Free, updated daily."}[LANGUE];if(d)document.querySelector('meta[name=description]').content=d}
document.querySelectorAll('[data-t]').forEach(e=>{if(BL[e.dataset.t])e.innerHTML=BL[e.dataset.t][k]});
noeud(document.body);
const O=new MutationObserver(L=>{L.forEach(m=>m.type==='characterData'?noeud(m.target):m.addedNodes.forEach(noeud));O.takeRecords()});
O.observe(document.body,{childList:true,subtree:true,characterData:true});
return t})();
