#!/usr/bin/env python3
"""Generates redesign/sections/integracje.html (app wall + one hidden <article> per app for the detail panel)."""
import json, re, html, pathlib

SEC = pathlib.Path('/Users/pauls/claude-projects/personal-page/redesign/sections')
ICONS = json.loads((SEC / 'icons.json').read_text(encoding='utf-8'))
WA = 'https://wa.me/48500864204'

CATS = [('kom', 'Komunikacja i telefonia'), ('crm', 'CRM, sprzedaż i zespół'), ('shop', 'Sklepy, strony i marketplace'),
        ('pay', 'Płatności'), ('ship', 'Dostawa'), ('erp', 'Księgowość, ERP i magazyn'), ('docs', 'Dokumenty i podpis'),
        ('data', 'Dane i analityka'), ('book', 'Rezerwacje i kalendarze'), ('ai', 'Automatyzacja i AI')]
REMAP = {'gmail': 'kom', 'outlook': 'kom', 'slack': 'kom', 'sheets': 'data', 'calendar': 'book', 'drive': 'docs', 'notion': 'docs',
         'calendly': 'book', 'woo': 'shop', 'shopify': 'shop', 'wordpress': 'shop', 'make': 'ai', 'n8n': 'ai', 'zapier': 'ai',
         'openai': 'ai', 'claude': 'ai', 'elevenlabs': 'ai', 'supabase': 'data', 'cloudflare': 'data', 'airtable': 'data'}
CATN = dict(CATS)
TIME = 'Prosta integracja: kilka dni. Pełny proces z kilkoma systemami: od dwóch do kilku tygodni.'

# slug, icon name, display name (may contain &shy;), category, what, benefits, how, flow, related
APPS = [
 ('telegram', 'Telegram', 'Telegram', 'kom',
  'Komunikator z otwartym, bezpłatnym Bot API. Boty mogą odpowiadać na wiadomości, wysyłać powiadomienia i obsługiwać przyciski w czatach i grupach.',
  ['Powiadomienia o zamówieniach, płatnościach i błędach trafiają do zespołu od razu.',
   'Bot odpowiada na powtarzalne pytania o każdej porze, a trudniejsze sprawy przekazuje ludziom.',
   'Sterujesz procesem z telefonu: przycisk w czacie zatwierdza, wstrzymuje albo włącza automatykę.'],
  ['Tworzymy bota w BotFather i bezpiecznie przechowujemy jego token.',
   'Łączymy go z Twoimi systemami przez Bot API i webhooki.',
   'Ustalamy, kto dostaje jakie powiadomienia, i testujemy na prawdziwych przypadkach.'],
  ['Nowe zamówienie w sklepie', 'Bot wysyła do grupy zespołu kwotę i produkt', 'Przycisk „Przyjmij” zmienia status zamówienia', 'Klient dostaje e-mail z potwierdzeniem'],
  ['whatsapp', 'woo', 'n8n']),
 ('whatsapp', 'WhatsApp', 'WhatsApp', 'kom',
  'Jeden z najpopularniejszych komunikatorów na świecie. Firmy łączą go ze swoimi systemami przez WhatsApp Business Platform (Cloud API) od Meta.',
  ['Klienci piszą tam, gdzie już są — bez instalowania czegokolwiek nowego.',
   'Asystent AI odpowiada od razu i przekazuje zespołowi sprawy, które wymagają człowieka.',
   'Przypomnienia o wizytach i statusy zamówień wychodzą automatycznie.'],
  ['Konfigurujemy konto WhatsApp Business w Meta i weryfikujemy numer firmy.',
   'Podłączamy Cloud API przez webhooki do asystenta AI lub CRM.',
   'Przygotowujemy szablony wiadomości do akceptacji Meta i ustawiamy przekazywanie rozmów.'],
  ['Klient pyta na WhatsAppie o wolny termin', 'Asystent sprawdza kalendarz i proponuje godziny', 'Rezerwacja trafia do Google Calendar', 'Dzień przed wizytą klient dostaje przypomnienie'],
  ['calendar', 'claude', 'hubspot']),
 ('instagram', 'Instagram', 'Instagram', 'kom',
  'Serwis Meta do zdjęć i wideo, w którym klienci często piszą do firm w wiadomościach prywatnych. Konta profesjonalne obsługują wiadomości przez oficjalne API Meta.',
  ['Odpowiedź na wiadomość prywatną w kilka sekund — także wieczorem i w weekend.',
   'Pytania o cenę i dostępność obsłużone według Twojej oferty, bez kopiowania gotowców.',
   'Kontakty z Instagrama trafiają do CRM ze źródłem, więc widać, co przynosi sprzedaż.'],
  ['Łączymy konto profesjonalne z aplikacją w Meta for Developers i przechodzimy jej weryfikację.',
   'Odbieramy wiadomości przez webhooki i odpowiadamy przez API.',
   'Uczymy asystenta Twojej oferty i ustawiamy przejęcie rozmowy przez człowieka.'],
  ['Klient pyta w wiadomości prywatnej o cenę', 'Asystent odpowiada według Twojego cennika', 'Klient zostawia numer telefonu', 'Kontakt trafia do Pipedrive jako nowy lead'],
  ['messenger', 'pipedrive', 'openai']),
 ('messenger', 'Messenger', 'Messenger', 'kom',
  'Komunikator Meta połączony ze stronami firmowymi na Facebooku. Messenger Platform pozwala systemom odbierać i wysyłać wiadomości w imieniu Twojej strony.',
  ['Wiadomości ze strony na Facebooku nie czekają do rana.',
   'Odpowiedzi zgodne z ofertą i cennikiem, w tym samym tonie co reszta komunikacji.',
   'Historia rozmowy zapisuje się przy kliencie w CRM.'],
  ['Podłączamy stronę na Facebooku do aplikacji Meta z potrzebnymi uprawnieniami.',
   'Nowe wiadomości odbieramy przez webhooki, odpowiedzi wysyłamy przez Send API.',
   'Ustalamy, kiedy rozmowę przejmuje zespół w skrzynce Meta Business Suite.'],
  ['Ktoś pisze do Twojej strony w niedzielę wieczorem', 'Asystent odpowiada i zbiera potrzebę oraz kontakt', 'W HubSpot powstaje kontakt z historią rozmowy', 'W poniedziałek handlowiec ma gotowe zgłoszenie'],
  ['instagram', 'hubspot', 'whatsapp']),
 ('gmail', 'Gmail', 'Gmail', 'google',
  'Poczta Google, także w ramach Google Workspace. Gmail API pozwala po autoryzacji OAuth czytać, oznaczać i wysyłać wiadomości.',
  ['Zapytania z poczty same trafiają do właściwej osoby albo do CRM.',
   'Faktury i załączniki zapisują się w odpowiednich folderach.',
   'AI przygotowuje szkic odpowiedzi — człowiek tylko sprawdza i wysyła.'],
  ['Autoryzujemy dostęp przez OAuth z najwęższym potrzebnym zakresem uprawnień.',
   'Nowe wiadomości odbieramy przez Gmail API: powiadomienia push lub cykliczne sprawdzanie.',
   'Ustawiamy reguły: etykiety, przekazanie dalej, szkic odpowiedzi, zapis załącznika.'],
  ['Klient wysyła zapytanie ofertowe', 'AI rozpoznaje temat i wyciąga dane kontaktowe', 'Kontakt trafia do Google Sheets', 'W Gmailu czeka szkic odpowiedzi do zatwierdzenia'],
  ['drive', 'sheets', 'openai']),
 ('outlook', 'Outlook', 'Outlook', 'kom',
  'Poczta i kalendarz Microsoft 365. Dostęp do skrzynek, kalendarzy i kontaktów daje Microsoft Graph API.',
  ['E-maile od klientów same trafiają do właściwej osoby albo do CRM.',
   'Spotkania umówione w czacie lub formularzu od razu pojawiają się w kalendarzu.',
   'Załączniki trafiają do OneDrive lub SharePoint, w ustalonej strukturze folderów.'],
  ['Rejestrujemy aplikację w Microsoft Entra ID z minimalnymi uprawnieniami.',
   'Zmiany w skrzynce i kalendarzu odbieramy przez subskrypcje Microsoft Graph (webhooki).',
   'Ustawiamy reguły i testujemy je na koncie testowym, zanim trafią na skrzynki zespołu.'],
  ['Wiadomość z prośbą o wycenę', 'AI wyciąga dane i nadaje priorytet', 'W Pipedrive powstaje lead z zadaniem', 'Handlowiec ma termin w kalendarzu Outlook'],
  ['pipedrive', 'calendly', 'claude']),
 ('sheets', 'Google Sheets', 'Google Sheets', 'google',
  'Arkusze kalkulacyjne Google, wspólne dla całego zespołu. Sheets API i Apps Script pozwalają systemom dopisywać, czytać i aktualizować dane.',
  ['Zamówienia, leady i płatności spływają do arkusza bez przepisywania.',
   'Arkusz staje się prostym panelem: zespół widzi aktualne liczby.',
   'Zmiana w arkuszu może uruchomić akcję: e-mail, wiadomość, aktualizację w sklepie.'],
  ['Łączymy się przez Google Sheets API — kontem serwisowym lub przez OAuth.',
   'Ustalamy kolumny i walidację, żeby dane były czyste od pierwszego wiersza.',
   'Dodajemy wyzwalacze w Apps Script, Make albo n8n.'],
  ['Formularz na stronie', 'Nowy wiersz w arkuszu z datą i źródłem', 'Handlowiec dostaje wiadomość na Slacku', 'Status w arkuszu zmienia się po odpowiedzi'],
  ['gmail', 'make', 'airtable']),
 ('calendar', 'Google Calendar', 'Google Calendar', 'google',
  'Kalendarz Google, w którym zespoły planują spotkania i wizyty. Calendar API pozwala sprawdzać wolne terminy i tworzyć wydarzenia z innych systemów.',
  ['Klient rezerwuje termin w czacie lub formularzu — bez telefonów tam i z powrotem.',
   'Przypomnienia przed wizytą wychodzą automatycznie.',
   'Wizyta od razu w kalendarzu właściwej osoby, bez podwójnych rezerwacji.'],
  ['Autoryzujemy dostęp tylko do wybranych kalendarzy.',
   'Sprawdzamy dostępność zapytaniem o wolne terminy i tworzymy wydarzenia przez API.',
   'Dodajemy przypomnienia: e-mail, SMS albo komunikator.'],
  ['Klient pisze na WhatsAppie', 'Asystent proponuje trzy wolne terminy', 'Po wyborze w kalendarzu powstaje wydarzenie', 'Dzień wcześniej klient dostaje przypomnienie'],
  ['whatsapp', 'calendly', 'elevenlabs']),
 ('drive', 'Google Drive', 'Google Drive', 'google',
  'Dysk Google do przechowywania i udostępniania plików. Drive API pozwala automatycznie tworzyć foldery, zapisywać pliki i nadawać uprawnienia.',
  ['Umowy, faktury i zdjęcia same trafiają do właściwych folderów.',
   'Dokumenty z szablonu wypełniają się danymi klienta.',
   'Dostęp dla klienta lub zespołu nadawany i odbierany automatycznie.'],
  ['Ustalamy strukturę folderów i miejsce na pliki, np. dysk współdzielony.',
   'Łączymy się przez Drive API kontem serwisowym lub przez OAuth.',
   'Ustawiamy nazewnictwo plików, uprawnienia i porządek w archiwum.'],
  ['Klient akceptuje zamówienie', 'System tworzy folder klienta na Dysku', 'Umowa i faktura zapisują się w PDF', 'Zespół dostaje link na Slacku'],
  ['gmail', 'sheets', 'notion']),
 ('notion', 'Notion', 'Notion', 'crm',
  'Przestrzeń na notatki, bazy danych i dokumentację zespołu. Notion API pozwala tworzyć strony i aktualizować bazy z innych systemów.',
  ['Zgłoszenia, zadania i notatki ze spotkań trafiają do bazy bez kopiowania.',
   'Baza wiedzy w Notion może zasilać asystenta AI dla klientów lub zespołu.',
   'Statusy zmieniają się same, gdy coś dzieje się w innych narzędziach.'],
  ['Tworzymy integrację w Notion i udostępniamy jej tylko potrzebne strony i bazy.',
   'Łączymy przez Notion API — bezpośrednio albo przez Make lub n8n — z uwzględnieniem limitów zapytań.',
   'Projektujemy pola bazy tak, żeby dane z automatyzacji były czytelne dla ludzi.'],
  ['Spotkanie z klientem się kończy', 'AI streszcza notatki i wypisuje ustalenia', 'W Notion powstaje strona z zadaniami', 'Osoby odpowiedzialne dostają powiadomienie na Slacku'],
  ['slack', 'claude', 'drive']),
 ('slack', 'Slack', 'Slack', 'crm',
  'Komunikator do pracy zespołowej z kanałami tematycznymi. Aplikacje Slack mogą wysyłać wiadomości, reagować na zdarzenia i obsługiwać przyciski.',
  ['Nowy lead, płatność albo błąd — od razu na właściwym kanale.',
   'Decyzje jednym kliknięciem: zatwierdź, odrzuć, przypisz.',
   'Asystent AI na Slacku odpowiada zespołowi na podstawie firmowej wiedzy.'],
  ['Tworzymy aplikację Slack z minimalnymi uprawnieniami i instalujemy ją w Twoim workspace.',
   'Wysyłamy wiadomości przez Web API, a zdarzenia odbieramy przez Events API.',
   'Budujemy interaktywne wiadomości (Block Kit) z przyciskami do akcji.'],
  ['Nowy lead z formularza', 'Wiadomość na kanale sprzedaży z przyciskiem „Biorę”', 'Kliknięcie przypisuje lead w HubSpot', 'Zespół widzi, kto prowadzi sprawę'],
  ['hubspot', 'notion', 'sheets']),
 ('hubspot', 'HubSpot', 'HubSpot', 'crm',
  'Platforma CRM do sprzedaży, marketingu i obsługi klienta. Ma rozbudowane API do kontaktów, firm i transakcji oraz webhooki.',
  ['Leady z każdego kanału trafiają do CRM z pełnym kontekstem.',
   'Handlowcy nie przepisują danych — źródło i historia uzupełniają się same.',
   'AI przygotowuje podsumowanie klienta przed rozmową.'],
  ['Łączymy się przez oficjalne API HubSpot z tokenem o ograniczonych uprawnieniach.',
   'Synchronizujemy kontakty i transakcje przez API i webhooki.',
   'Mapujemy pola i etapy lejka tak, jak pracuje Twój zespół.'],
  ['Wiadomość przez Messengera', 'Asystent zbiera potrzebę i kontakt', 'W HubSpot powstaje kontakt i transakcja', 'Handlowiec dostaje zadanie z terminem'],
  ['messenger', 'slack', 'gmail']),
 ('pipedrive', 'Pipedrive', 'Pipedrive', 'crm',
  'CRM dla zespołów sprzedaży zbudowany wokół lejka. API i webhooki pozwalają tworzyć leady, deale i aktywności z innych systemów.',
  ['Każde zapytanie od razu w lejku — nic nie ginie w skrzynce.',
   'Kolejny krok i przypomnienie ustawiają się same.',
   'Wygrany deal uruchamia umowę, płatność i e-mail powitalny.'],
  ['Łączymy się przez Pipedrive API — tokenem lub przez OAuth.',
   'Webhooki informują automatyzacje o zmianie etapu deala.',
   'Ustawiamy pola, etapy i właścicieli zgodnie z Twoim procesem sprzedaży.'],
  ['Deal przechodzi na etap „Wygrany”', 'System generuje umowę z szablonu', 'Klient dostaje link do płatności w Stripe', 'Po opłaceniu zespół widzi powiadomienie na Slacku'],
  ['stripe', 'instagram', 'outlook']),
 ('stripe', 'Stripe', 'Stripe', 'pay',
  'Globalna platforma płatności online: karty, portfele, subskrypcje i lokalne metody płatności — w Polsce m.in. BLIK i Przelewy24.',
  ['Klient płaci kartą, BLIK-iem lub portfelem, a zamówienie samo zmienia status.',
   'Subskrypcje i płatności cykliczne bez ręcznego pilnowania terminów.',
   'Faktura, dostęp i powiadomienie wychodzą zaraz po płatności.'],
  ['Wdrażamy Stripe Checkout lub Payment Links — dane kart nie trafiają na Twój serwer.',
   'Webhooki Stripe potwierdzają płatność, a my sprawdzamy podpis każdego zdarzenia.',
   'Testujemy całość w trybie testowym, zanim włączymy płatności na żywo.'],
  ['Klient płaci w Stripe Checkout', 'Webhook potwierdza płatność', 'Konto w aplikacji aktywuje się samo', 'Klient dostaje fakturę i e-mail powitalny'],
  ['supabase', 'woo', 'pipedrive']),
 ('p24', 'Przelewy24', 'Przelewy24', 'pay',
  'Polska bramka płatności. Obsługuje BLIK, szybkie przelewy z polskich banków i karty płatnicze.',
  ['Klienci płacą tak, jak lubią w Polsce: BLIK-iem lub szybkim przelewem.',
   'Zamówienie zmienia status od razu po potwierdzeniu płatności.',
   'Produkt i faktura trafiają do klienta bez ręcznego sprawdzania konta.'],
  ['Podłączamy REST API Przelewy24 albo gotowy moduł sklepu.',
   'Po powiadomieniu o płatności weryfikujemy transakcję w API — dopiero wtedy zamówienie jest opłacone.',
   'Testujemy w środowisku sandbox, potem przechodzimy na produkcję.'],
  ['Płatność w Przelewy24', 'Zamówienie oznaczone jako opłacone', 'Klient dostaje produkt i fakturę', 'Zespół widzi powiadomienie w Telegramie'],
  ['woo', 'blik', 'telegram']),
 ('payu', 'PayU', 'PayU', 'pay',
  'Bramka płatności popularna w Polsce. Obsługuje BLIK, szybkie przelewy i karty, a także raty i płatności odroczone.',
  ['Wiele metod płatności w jednej integracji.',
   'Statusy płatności synchronizują się z zamówieniami automatycznie.',
   'Zwroty obsługiwane z Twojego systemu, bez logowania do panelu.'],
  ['Podłączamy REST API PayU albo oficjalną wtyczkę sklepu.',
   'Odbieramy powiadomienia o zmianie statusu i sprawdzamy ich podpis.',
   'Testujemy w sandboksie PayU, potem włączamy produkcję.'],
  ['Klient wybiera płatność PayU w koszyku', 'PayU przysyła powiadomienie o opłaceniu', 'Zamówienie przechodzi do realizacji', 'Magazyn widzi je na liście w Google Sheets'],
  ['blik', 'shopify', 'sheets']),
 ('blik', 'BLIK', 'BLIK', 'pay',
  'Polski standard płatności mobilnych: klient wpisuje 6-cyfrowy kod z aplikacji banku i potwierdza płatność w tej aplikacji. Firmy przyjmują BLIK przez bramki płatności, np. Przelewy24, PayU lub Stripe.',
  ['Płatność na telefonie bez wpisywania danych karty.',
   'Potwierdzenie przychodzi od razu, więc zamówienie można realizować bez czekania.',
   'Kod BLIK wpisywany bezpośrednio na Twojej stronie — jeśli bramka obsługuje ten wariant.'],
  ['Dobieramy bramkę z potrzebnym wariantem BLIK: przekierowanie, kod na stronie lub płatności cykliczne.',
   'Podłączamy ją do sklepu lub aplikacji i obsługujemy statusy płatności przez webhooki.',
   'Testujemy na telefonie cały scenariusz, łącznie z odrzuconą i przerwaną płatnością.'],
  ['Klient wpisuje kod BLIK w koszyku', 'Potwierdza płatność w aplikacji banku', 'Bramka wysyła potwierdzenie do sklepu', 'Zamówienie idzie do realizacji, klient dostaje e-mail'],
  ['p24', 'payu', 'stripe']),
 ('woo', 'WooCommerce', 'Woo&shy;Commerce', 'shop',
  'Darmowa wtyczka open source, która zamienia WordPressa w sklep internetowy. Ma REST API i webhooki do zamówień, produktów i klientów.',
  ['Zamówienia realizują się same: płatność, produkt, faktura, powiadomienie.',
   'Stany magazynowe i ceny zgodne z innymi systemami.',
   'Opisy produktów i odpowiedzi dla klientów przygotowane z pomocą AI.'],
  ['Generujemy klucze REST API z ograniczonymi uprawnieniami.',
   'Webhooki WooCommerce informują o nowych i opłaconych zamówieniach.',
   'Logikę umieszczamy w automatyzacji lub lekkiej wtyczce, żeby nie spowalniać sklepu.'],
  ['Opłacone zamówienie w WooCommerce', 'Klient dostaje produkt z instrukcją', 'Faktura wystawia się automatycznie', 'Zespół dostaje powiadomienie w Telegramie'],
  ['p24', 'wordpress', 'telegram']),
 ('shopify', 'Shopify', 'Shopify', 'shop',
  'Platforma sklepów internetowych w modelu SaaS: hosting, bezpieczeństwo i aktualizacje są po stronie Shopify. Integracje działają przez Admin API (GraphQL) i webhooki.',
  ['Zamówienia, klienci i stany magazynowe zsynchronizowane z resztą firmy.',
   'Asystent AI zna status zamówienia i odpowiada klientom konkretnie.',
   'Raporty sprzedaży trafiają same do arkusza lub panelu.'],
  ['Tworzymy aplikację z dostępem do Admin API tylko w potrzebnym zakresie.',
   'Subskrybujemy webhooki: nowe zamówienie, zwrot, zmiana stanu magazynu.',
   'Testujemy na sklepie deweloperskim, zanim włączymy integrację w Twoim sklepie.'],
  ['Klient pyta na czacie, gdzie jest paczka', 'Asystent sprawdza zamówienie w Shopify', 'Podaje status i link do śledzenia', 'Nietypową sprawę przekazuje zespołowi'],
  ['payu', 'sheets', 'openai']),
 ('wordpress', 'WordPress', 'WordPress', 'shop',
  'Najpopularniejszy system zarządzania treścią na świecie, open source. REST API, wtyczki i hooki pozwalają łączyć go z innymi systemami.',
  ['Formularze ze strony trafiają prosto do CRM i komunikatora.',
   'Treści strony — oferta, FAQ, wpisy — mogą zasilać asystenta AI na czacie.',
   'Publikacja treści częściowo zautomatyzowana, zawsze z akceptacją człowieka.'],
  ['Łączymy się przez REST API z hasłem aplikacji i ograniczoną rolą użytkownika.',
   'Zdarzenia na stronie obsługujemy hookami w lekkiej wtyczce lub webhookami formularza.',
   'Po wdrożeniu pilnujemy aktualizacji, kopii zapasowych i szybkości strony.'],
  ['Formularz kontaktowy na stronie', 'Dane trafiają do HubSpot', 'Klient dostaje e-mail z odpowiedzią', 'Handlowiec widzi zgłoszenie na Slacku'],
  ['woo', 'hubspot', 'cloudflare']),
 ('make', 'Make', 'Make', 'auto',
  'Wizualna platforma do automatyzacji, dawniej Integromat. Scenariusze łączą aplikacje bez pisania kodu, a gdy trzeba — przez własne zapytania HTTP.',
  ['Szybkie wdrożenie dzięki gotowym modułom aplikacji.',
   'Twój zespół widzi proces jako schemat i rozumie, co się dzieje.',
   'Krok procesu zmienisz bez przepisywania kodu.'],
  ['Rozpisujemy proces i dobieramy gotowe moduły aplikacji.',
   'Budujemy scenariusz z obsługą błędów i alertem, gdy coś się zatrzyma.',
   'Scenariusz zostaje na Twoim koncie Make, razem z krótką instrukcją.'],
  ['Nowy wiersz w Google Sheets', 'Make tworzy kontakt w HubSpot', 'Gmail wysyła e-mail powitalny', 'Co tydzień podsumowanie trafia na Slacka'],
  ['sheets', 'hubspot', 'airtable']),
 ('n8n', 'n8n', 'n8n', 'auto',
  'Narzędzie do automatyzacji z edytorem wizualnym i możliwością dopisania kodu. Działa na Twoim serwerze (self-hosted) albo w chmurze n8n.',
  ['Dane mogą zostać na Twoim serwerze — ważne przy danych osobowych i RODO.',
   'Na własnym serwerze nie płacisz za liczbę uruchomień workflow.',
   'Złożone procesy z AI, warunkami i pętlami w jednym miejscu.'],
  ['Instalujemy n8n na Twoim serwerze (np. Docker na VPS) albo konfigurujemy n8n Cloud.',
   'Budujemy workflow z obsługą błędów, logami i powiadomieniami.',
   'Dbamy o aktualizacje, kopie zapasowe i bezpieczny dostęp.'],
  ['E-mail z fakturą od dostawcy', 'n8n zapisuje PDF na Dysku Google', 'AI odczytuje kwotę i termin płatności', 'Pozycja trafia do arkusza, księgowość dostaje przypomnienie'],
  ['supabase', 'claude', 'telegram']),
 ('zapier', 'Zapier', 'Zapier', 'auto',
  'Platforma no-code do automatyzacji z bardzo dużą biblioteką gotowych integracji. Każdy proces (Zap) działa według schematu: wyzwalacz, potem akcje.',
  ['Najszybszy start, gdy Twoje narzędzia mają gotowe integracje.',
   'Proste procesy działają bez programisty i bez własnego serwera.',
   'Łatwo dodać kolejną aplikację, gdy firma rośnie.'],
  ['Sprawdzamy, czy Twoje aplikacje mają w Zapierze potrzebne wyzwalacze i akcje.',
   'Budujemy Zapy z filtrami i ścieżkami, a braki uzupełniamy webhookami.',
   'Pilnujemy limitu zadań w planie, żeby koszty nie rosły niezauważenie.'],
  ['Nowa rezerwacja w Calendly', 'Zapier dodaje kontakt do CRM', 'Zespół dostaje wiadomość na Slacku', 'Po spotkaniu klient dostaje e-mail z podsumowaniem'],
  ['calendly', 'make', 'slack']),
 ('openai', 'OpenAI', 'OpenAI', 'ai',
  'Firma, która tworzy modele GPT i ChatGPT. Przez OpenAI API wykorzystujemy te modele w Twoich procesach: do tekstu, dokumentów, obrazów i mowy.',
  ['Asystent odpowiada klientom w Twoim stylu, na podstawie Twojej oferty.',
   'E-maile, dokumenty i zgłoszenia klasyfikowane i streszczane automatycznie.',
   'Nagrania rozmów zamienione na tekst i gotowe notatki.'],
  ['Dobieramy model do zadania: jakość, szybkość i koszt.',
   'Łączymy go przez API z Twoją bazą wiedzy i narzędziami (function calling).',
   'Ustawiamy limity, testy jakości odpowiedzi i momenty, w których decyduje człowiek.'],
  ['Klient wysyła zdjęcie usterki i opis', 'Model rozpoznaje problem i kategorię', 'Zgłoszenie trafia do właściwego technika', 'Klient dostaje potwierdzenie z kolejnym krokiem'],
  ['claude', 'elevenlabs', 'whatsapp']),
 ('claude', 'Claude', 'Claude', 'ai',
  'Rodzina modeli AI firmy Anthropic, mocna w analizie długich dokumentów, pisaniu i pracy z narzędziami. Dostępna przez Claude API, Amazon Bedrock i Google Cloud Vertex AI.',
  ['Analiza długich umów, ofert i dokumentacji ze wskazaniem konkretnych fragmentów.',
   'Asystent, który trzyma się Twoich zasad i tonu komunikacji.',
   'Agenci AI wykonują zadania w Twoich narzędziach, pod kontrolą człowieka.'],
  ['Dobieramy model Claude do zadania i przygotowujemy instrukcje z przykładami.',
   'Łączymy go przez API z Twoimi danymi i narzędziami (tool use), np. z CRM.',
   'Testujemy na prawdziwych przypadkach i ustalamy, które działania wymagają akceptacji.'],
  ['Zapytanie przetargowe w PDF', 'Claude wyciąga wymagania i terminy', 'W Notion powstaje lista do sprawdzenia', 'Zespół dostaje skrót na Slacku'],
  ['notion', 'openai', 'n8n']),
 ('elevenlabs', 'ElevenLabs', 'Eleven&shy;Labs', 'ai',
  'Platforma AI do mowy: realistyczna synteza głosu w wielu językach, w tym po polsku, rozpoznawanie mowy i agenci głosowi do rozmów telefonicznych.',
  ['Agent głosowy odbiera telefony i umawia wizyty, gdy zespół jest zajęty.',
   'Lektor do filmów, instrukcji i reklam bez nagrań w studiu.',
   'Nagrania rozmów zamienione na tekst i notatki.'],
  ['Dobieramy głos z biblioteki albo klonujemy go — zawsze za zgodą właściciela.',
   'Łączymy przez API ElevenLabs syntezę mowy lub agenta głosowego z numerem telefonu.',
   'Podpinamy kalendarz, CRM i przekazanie rozmowy człowiekowi.'],
  ['Klient dzwoni po godzinach pracy', 'Agent głosowy odbiera i pyta o potrzebę', 'Proponuje termin z Google Calendar', 'Rano zespół widzi zapis rozmowy i rezerwację'],
  ['calendar', 'claude', 'hubspot']),
 ('supabase', 'Supabase', 'Supabase', 'data',
  'Platforma open source oparta na PostgreSQL: baza danych, logowanie użytkowników, przechowywanie plików i funkcje serwerowe w jednym miejscu.',
  ['Solidny fundament pod aplikację, panel klienta albo narzędzie wewnętrzne.',
   'Dane w prawdziwej bazie SQL zamiast w rozproszonych arkuszach.',
   'Wyszukiwanie semantyczne (pgvector) dla asystenta AI na Twoich dokumentach.'],
  ['Projektujemy tabele i zasady dostępu (Row Level Security).',
   'Łączymy aplikację i automatyzacje przez API, Edge Functions i webhooki bazy.',
   'Wybieramy region serwerów, np. w UE, i dbamy o kopie zapasowe.'],
  ['Klient loguje się do panelu', 'Widzi status zlecenia z bazy Supabase', 'Dodaje plik do zlecenia', 'Zespół dostaje powiadomienie, status zmienia się na żywo'],
  ['stripe', 'n8n', 'cloudflare']),
 ('cloudflare', 'Cloudflare', 'Cloudflare', 'data',
  'Globalna sieć, która przyspiesza i chroni strony: DNS, CDN i ochrona przed atakami. Do tego Workers — kod uruchamiany na serwerach blisko użytkownika.',
  ['Szybsza i lepiej chroniona strona, także przy dużym ruchu.',
   'Lekkie API i odbiór webhooków na Workers, bez utrzymywania serwera.',
   'Pliki w R2 bez opłat za transfer wychodzący.'],
  ['Przenosimy DNS do Cloudflare i włączamy SSL oraz cache.',
   'Logikę integracji uruchamiamy w Workers, np. odbiór webhooków płatności.',
   'Ustawiamy reguły bezpieczeństwa, limity zapytań i monitoring.'],
  ['Bramka płatności wysyła webhook', 'Worker sprawdza podpis i zapisuje płatność', 'Klient od razu dostaje dostęp', 'Wszystko działa bez osobnego serwera'],
  ['supabase', 'wordpress', 'stripe']),
 ('airtable', 'Airtable', 'Airtable', 'data',
  'Baza danych w formie wygodnej tabeli: prosta jak arkusz, ale z relacjami, widokami i formularzami. Ma API i własne automatyzacje.',
  ['Jedno źródło prawdy zamiast kilku arkuszy.',
   'Proste panele (Interfaces) dla zespołu bez budowania aplikacji.',
   'Dane z formularzy, sklepu i CRM w jednej bazie, automatycznie.'],
  ['Projektujemy strukturę: tabele, relacje i pola.',
   'Łączymy przez Airtable API (token dostępu) albo przez Make lub n8n.',
   'Ustawiamy uprawnienia i widoki dla każdej roli w zespole.'],
  ['Zgłoszenie z formularza', 'Rekord w Airtable z przypisaną osobą', 'AI dopisuje kategorię i priorytet', 'Kierownik widzi wszystko w jednym panelu'],
  ['make', 'sheets', 'slack']),
 ('calendly', 'Calendly', 'Calendly', 'crm',
  'Narzędzie do umawiania spotkań: klient sam wybiera wolny termin z Twojego kalendarza. API i webhooki informują inne systemy o nowych i odwołanych rezerwacjach.',
  ['Bez wymiany wiadomości o terminach — klient wybiera sam.',
   'Każda rezerwacja trafia do CRM z odpowiedziami z formularza.',
   'Przed spotkaniem AI przygotowuje notatkę o kliencie.'],
  ['Łączymy Calendly z kalendarzem Google lub Outlook.',
   'Odbieramy webhooki o rezerwacjach i odwołaniach (wymagają płatnego planu Calendly).',
   'Kierujemy dane do CRM, komunikatora i przypomnień.'],
  ['Klient rezerwuje rozmowę w Calendly', 'Kontakt trafia do Pipedrive jako lead', 'AI przygotowuje notatkę o firmie klienta', 'Handlowiec dostaje ją na Slacku przed spotkaniem'],
  ['calendar', 'pipedrive', 'zapier']),
]

FEATURED = [a[0] for a in APPS]                 # the 30 shown on the home page
APPS = [(a[0], a[1], a[2], REMAP.get(a[0], a[3]), *a[4:]) for a in APPS]
MORE = {}                                        # page copy of the new apps (lead, uses, faq, scene) for apps_gen.py
for f in sorted(SEC.glob('integracje_more_*.json')):
    for slug, v in json.loads(f.read_text(encoding='utf-8')).items():
        APPS.append((slug, v['name'], v['name'], v['cat'], v['what'], v['benefits'], v['how'], v['flow'], v['related']))
        MORE[slug] = v
import brand
assert all(brand.known(a[1]) for a in APPS), [a[1] for a in APPS if not brand.known(a[1])]
BY = {a[0]: a for a in APPS}
for a in APPS:
    assert len(a[5]) == 3 and len(a[6]) == 3 and len(a[7]) == 4 and len(a[8]) == 3, a[0]
    a[8][:] = [r for r in a[8] if r in BY and r != a[0]]

ACC = {'Microsoft Teams': '#5059C9', 'monday.com': '#6161FF', 'PayU': '#A6C307', 'Outlook': '#0078D4', 'Instagram': '#E1306C',
       'Messenger': '#0084FF', 'Google Drive': '#1FA463', 'Slack': '#4A154B', 'Microsoft Excel': '#107C41', 'SharePoint': '#038387',
       'OneDrive': '#0364B8', 'Power BI': '#E8B12E', 'Power Automate': '#0066FF', 'Microsoft Bookings': '#0B7A75'}


def color(slug):
    name = BY[slug][1]
    if name in ACC: return ACC[name]
    v = ICONS.get(name, '')
    m = re.search(r'--c:(#[0-9A-Fa-f]{3,8})', v)
    return m.group(1) if m else brand.BRANDS[brand.known(name)].get('a', '')


def icon_def(slug):
    return brand.icon(BY[slug][1], 'int-lg')


icon_use = icon_def


def cstyle(slug, extra=''):
    c = color(slug); s = (f'--c:{c};' if c else '') + extra
    return f' style="{s}"' if s else ''


e = lambda s: html.escape(s, quote=False)
ARROW_R = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
ARROW_L = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6"/></svg>'
CLOSE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>'
CLOCK = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/></svg>'

URL = {a[0]: {'sheets': 'google-sheets', 'calendar': 'google-calendar', 'drive': 'google-drive', 'p24': 'przelewy24', 'woo': 'woocommerce'}.get(a[0], a[0]) for a in APPS}
N_ALL = len(APPS)


SEARCH = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4 4"/></svg>'


def wall(apps, full):
    """The app wall. Home: the 30 main apps + a link to all; integrations/: all apps with search."""
    L = []
    w = L.append
    if full:
        w('<!--S:integracje-->')                       # keeps the wall's CSS/JS on the integrations page
        w('<section class="int-sec int-full" id="integracje" aria-label="Wszystkie integracje">')
        w('  <div class="wrap">')
    else:
        w('<section class="int-sec" id="integracje" aria-labelledby="int-h">')
        w('  <div class="wrap">')
        w('    <div class="int-head">')
        w('      <div class="sec-head" data-reveal><span class="eyebrow">Integracje</span><h2 class="h2" id="int-h">Pracujemy z aplikacjami, <em>które już znasz.</em></h2><p class="lead">Podłączamy asystentów AI i automatyzacje do narzędzi, z których Twoja firma już korzysta. Zespół pracuje tam, gdzie pracował, a dane same przepływają między systemami.</p></div>')
        w('      <ul class="int-pts" data-reveal style="--i:1">')
        for t in ['Oficjalne API, webhooki i sprawdzone konektory', 'Zespół zostaje przy swoich narzędziach', 'Opiekujemy się integracją po wdrożeniu']:
            w(f'        <li>{e(t)}</li>')
        w('      </ul>')
        w('    </div>')
    cats = [(k, n) for k, n in CATS if any(a[3] == k for a in apps)]
    w('    <div class="int-bar" data-reveal style="--i:2">')
    if full:
        w(f'      <label class="int-search">{SEARCH}<input type="search" class="int-q" placeholder="Szukaj aplikacji" aria-label="Szukaj aplikacji" autocomplete="off"></label>')
    w('      <div class="int-chips" role="group" aria-label="Filtruj według kategorii">')
    w('        <button type="button" class="int-chip" data-f="all" aria-pressed="true">Wszystkie</button>')
    for k, n in cats:
        w(f'        <button type="button" class="int-chip" data-f="{k}" aria-pressed="false">{e(n)}</button>')
    w('      </div>')
    w('    </div>')
    w('    <div class="int-wallw" data-reveal style="--i:3">')
    w('      <ul class="int-wall">')
    for i, a in enumerate(apps):
        slug, name, disp, cat = a[:4]
        w(f'        <li class="int-cell" data-cat="{cat}" data-app="{slug}" data-q="{e(name.lower())}"{cstyle(slug, f"--k:{i % 40}")}><a class="int-tile" href="integrations/{URL[slug]}/"><span class="int-ic">{icon_def(slug)}</span><span class="int-nm">{disp}</span></a></li>')
    w('      </ul>')
    if full:
        w('      <p class="int-none" hidden>Nie znaleźliśmy takiej aplikacji. Napisz do nas — sprawdzimy, czy ma API.</p>')
    w('    </div>')
    if not full:
        w(f'    <div class="int-all-w" data-reveal><a class="btn btn-line int-all" href="integrations/">Wszystkie integracje ({len(APPS)}) <span class="arr">→</span></a></div>')
    w('    <div class="int-more" data-reveal><p>Nie ma tu Twojego narzędzia? Jeśli ma API lub webhooki, zwykle możemy je podłączyć.</p>'
      f'<a class="int-ask" href="{WA}" target="_blank" rel="noopener">Zapytaj o swoje narzędzie{ARROW_R}</a></div>')
    w('  </div>')
    w('</section>')
    return '\n'.join(L) + '\n'


def main():
    home = [BY[s] for s in FEATURED]
    (SEC / 'integracje.html').write_text(wall(home, False), encoding='utf-8')
    order = {k: i for i, (k, _) in enumerate(CATS)}
    allapps = sorted(APPS, key=lambda a: (order[a[3]], a[0] not in FEATURED))
    (SEC / 'integracje-all.html').write_text(wall(allapps, True), encoding='utf-8')
    print(len(home), 'on home,', len(APPS), 'in total;', {k: sum(1 for a in APPS if a[3] == k) for k, _ in CATS})


if __name__ == '__main__':
    main()
