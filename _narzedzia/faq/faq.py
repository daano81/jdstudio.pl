# -*- coding: utf-8 -*-
"""Pytania FAQ (PL/EN/ES). Wstawia sekcję <section id="faq"> i schema FAQPage
do index.html, en/index.html, es/index.html i strony Leszno.
Uruchom: python3 _narzedzia/faq/faq.py  (z katalogu repo). Zmieniasz treść -> tylko tutaj."""
import json, re, html, os

FAQ = {
'pl': dict(kicker='Pytania i odpowiedzi', h2='Najczęstsze <span class="gold">pytania</span>',
  sub='To, o co właściciele firm pytają mnie najczęściej. Nie ma tu Twojego pytania? Zadzwoń albo napisz.',
  items=[
  ('Ile kosztuje strona internetowa?',
   'Wizytówka (jedna przewijana strona) kosztuje od 1 490 zł, a strona firmowa do 5 podstron od 2 990 zł. Każda dodatkowa wersja językowa to +490 zł. Asystent AI na stronie: od 990 zł + 79 zł/mies. „Szybka odpowiedź” (zapytania z formularza od razu na telefonie): od 690 zł + 59 zł/mies. Automatyzacja na zamówienie: od 1 490 zł. Opieka nad stroną: 49 zł/mies. lub 490 zł/rok. Ceny są końcowe, bez ukrytych kosztów. Płacisz 50% przed rozpoczęciem prac i 50% przed publikacją.'),
  ('Ile trwa zrobienie strony?',
   'Wizytówkę robię do 7 dni, stronę firmową do 14 dni. Czas liczę od otrzymania tekstów i zdjęć, a terminy dotyczą podstawowego zakresu. Bezpłatną próbkę dostajesz wcześniej, zanim cokolwiek zapłacisz.'),
  ('Czy muszę mieć gotowe teksty i zdjęcia?',
   'Nie. Pomagam z tekstami i zdjęciami. Wystarczy, że opowiesz mi o swojej firmie, usługach i cenach, a ja przygotuję z tego treść strony. Twoje własne zdjęcia (np. wnętrza, realizacji, zespołu) zawsze działają najlepiej, więc jeśli je masz, warto je wysłać.'),
  ('Co z domeną i hostingiem?',
   'Załatwiam je za Ciebie. Domena, hosting, certyfikat SSL i kopia zapasowa są w opiece nad stroną (49 zł/mies. lub 490 zł/rok). Jeśli masz już domenę, powiedz o tym na rozmowie, ustalimy, co z nią zrobić.'),
  ('Czy mogę sam zmieniać ceny i godziny otwarcia?',
   'Nie musisz. W opiece nad stroną drobne zmiany robię ja: ceny, godziny, zdjęcie albo komunikat, do 30 minut w miesiącu. Wystarczy SMS, WhatsApp lub e-mail, odpowiadam w ciągu 2 dni roboczych. Większe zmiany wyceniam osobno, od 150 zł.'),
  ('Co jeśli próbka strony mi się nie spodoba?',
   'Próbka jest bezpłatna i do niczego nie zobowiązuje. Możesz powiedzieć, co zmienić, albo zrezygnować i nic nie płacisz. Szczegóły i płatność ustalamy dopiero wtedy, gdy próbka Ci się spodoba.'),
  ('Jak działa asystent AI na stronie?',
   'To okienko czatu na Twojej stronie, które zna Twój cennik, usługi i godziny. Odpowiada klientom o każdej porze, zbiera imię i telefon i wysyła zapytanie na Twój e-mail. To, co mówi, ustalamy razem przed uruchomieniem. Kosztuje od 990 zł + 79 zł/mies. (abonament obejmuje koszty AI i poprawki odpowiedzi). Okienko „Szybkie pytania” w rogu strony jdstudio.pl to gotowe odpowiedzi, nie asystent AI.'),
  ('Ile kosztuje automatyzacja?',
   'Zależy, czy wybierasz gotową usługę, czy coś robionego specjalnie dla Ciebie. Gotowa „Szybka odpowiedź” kosztuje od 690 zł + 59 zł/mies.: zapytanie z formularza od razu trafia na Twój telefon, a klient dostaje maila, że wiadomość doszła. Automatyzacja na zamówienie, przygotowana od zera pod Twój sposób pracy, kosztuje od 1 490 zł, a dokładną cenę podaję po rozmowie, zanim zaczniemy. Większe wdrożenia i agentów AI wyceniam indywidualnie. Przypomnienia o wizytach i automatyczna obsługa maili będą dostępne wkrótce.'),
  ('Czy wystawiasz fakturę?',
   'Wystawiam rachunek, nie fakturę VAT. Ceny na stronie są cenami końcowymi.'),
  ('Czy dane moich klientów są bezpieczne?',
   'Tak. Asystent i automatyzacje zbierają tylko te dane, które są naprawdę potrzebne, np. imię i telefon do oddzwonienia. Wszystko ustawiam zgodnie z RODO i na Twoich kontach, więc dane zostają u Ciebie. Niczego nie sprzedaję ani nikomu nie udostępniam.'),
  ('Czy muszę znać się na technologii?',
   'Nie. Wszystko ustawiam za Ciebie, a potem pokazuję krok po kroku, jak z tego korzystać. Jeśli coś będzie niejasne, po prostu dzwonisz albo piszesz.'),
  ('Co jeśli asystent AI odpowie klientowi źle?',
   'Zanim go uruchomimy, razem ustalamy zasady i odpowiedzi, a potem testujemy go na prawdziwych pytaniach Twoich klientów. Jeśli później coś trzeba poprawić, robię to w ramach abonamentu. Gdy asystent nie zna odpowiedzi, nie zgaduje, tylko prosi klienta o kontakt z Tobą.'),
  ]),
'en': dict(kicker='Questions and answers', h2='Frequently asked <span class="gold">questions</span>',
  sub='What business owners ask me most often. Your question is not here? Call or write to me.',
  items=[
  ('How much does a website cost?',
   'A one-page website costs from 1,490 zł, and a business website with up to 5 subpages from 2,990 zł. Each additional language version is +490 zł. An AI assistant on your website: from 990 zł + 79 zł/month. “Quick reply” (form enquiries straight to your phone): from 690 zł + 59 zł/month. Custom automation: from 1,490 zł. Website care: 49 zł/month or 490 zł/year. All prices are final, with no hidden costs. You pay 50% before work starts and 50% before publication.'),
  ('How long does it take?',
   'A one-page website takes up to 7 days, a business website up to 14 days. The time is counted from when I receive your texts and photos, and applies to the basic scope. You get the free sample earlier, before you pay anything.'),
  ('Do I need to have texts and photos ready?',
   'No. I help with the copy and photos. Just tell me about your business, services and prices, and I will turn that into the website content. Your own photos (e.g. your premises, your work, your team) always work best, so if you have some, send them.'),
  ('What about the domain and hosting?',
   'I take care of them for you. Domain, hosting, SSL certificate and backups are included in website care (49 zł/month or 490 zł/year). If you already have a domain, tell me during our conversation and we will decide what to do with it.'),
  ('Can I change prices and opening hours myself?',
   'You do not have to. With website care I make small changes for you: prices, opening hours, a photo or an announcement, up to 30 minutes a month. Just send a text, WhatsApp or e-mail; I reply within 2 working days. Larger changes are quoted separately, from 150 zł.'),
  ('What if I do not like the sample?',
   'The sample is free and comes with no obligation. You can tell me what to change, or walk away and pay nothing. We agree on the details and payment only once you like the sample.'),
  ('How does the AI assistant work?',
   'It is a chat window on your website that knows your prices, services and opening hours. It answers customers at any time, collects their name and phone number and sends the enquiry to your e-mail. We agree together on what it says before it goes live. It costs from 990 zł + 79 zł/month (the subscription covers AI costs and adjustments to its answers). The “Quick questions” window in the corner of jdstudio.pl shows ready-made answers; it is not an AI assistant.'),
  ('How much does an automation cost?',
   'It depends on whether you choose a ready-made service or something built just for you. The ready-made “Quick reply” costs from 690 zł + 59 zł/month: an enquiry from your form goes straight to your phone, and the customer gets an e-mail confirming it arrived. A custom automation, built from scratch around the way you work, costs from 1,490 zł, and I give you the exact price after a conversation, before we start. Larger projects and AI agents are quoted individually. Appointment reminders and automatic e-mail handling are coming soon.'),
  ('Do you issue invoices?',
   'I issue a bill (rachunek), not a VAT invoice. The prices on this website are final.'),
  ('Is my customers’ data safe?',
   'Yes. The assistant and automations collect only what is really needed, such as a name and phone number for a call back. I set everything up in line with GDPR and on your own accounts, so the data stays with you. I never sell or share it with anyone.'),
  ('Do I need to be good with technology?',
   'No. I set everything up for you and then show you, step by step, how to use it. If anything is unclear, just call or message me.'),
  ('What if the AI assistant gives a customer a wrong answer?',
   'Before launch we agree together on the rules and answers, and then test it on real questions from your customers. If something needs fixing later, I do it as part of the subscription. When the assistant does not know the answer, it does not guess; it asks the customer to get in touch with you.'),
  ]),
'es': dict(kicker='Preguntas y respuestas', h2='Preguntas <span class="gold">frecuentes</span>',
  sub='Lo que más me preguntan los dueños de negocios. ¿No está tu pregunta? Llámame o escríbeme.',
  items=[
  ('¿Cuánto cuesta una página web?',
   'Una web de una página cuesta desde 1 490 zł, y una web de empresa de hasta 5 subpáginas desde 2 990 zł. Cada versión en otro idioma: +490 zł. Asistente de IA en tu web: desde 990 zł + 79 zł/mes. «Respuesta rápida» (las consultas del formulario, al instante en tu móvil): desde 690 zł + 59 zł/mes. Automatización a medida: desde 1 490 zł. Mantenimiento: 49 zł/mes o 490 zł/año. Los precios son finales, sin costes ocultos. Pagas el 50% antes de empezar y el 50% antes de publicar.'),
  ('¿Cuánto se tarda?',
   'Una web de una página, hasta 7 días; una web de empresa, hasta 14 días. El plazo cuenta desde que recibo los textos y las fotos y se refiere al alcance básico. La muestra gratuita la recibes antes, sin pagar nada.'),
  ('¿Necesito tener los textos y las fotos?',
   'No. Te ayudo con los textos y las fotos. Basta con que me cuentes sobre tu negocio, tus servicios y precios, y yo preparo el contenido. Tus propias fotos (del local, de tu trabajo, del equipo) siempre funcionan mejor, así que si las tienes, envíalas.'),
  ('¿Qué pasa con el dominio y el hosting?',
   'Me encargo yo. El dominio, el hosting, el certificado SSL y la copia de seguridad están incluidos en el mantenimiento (49 zł/mes o 490 zł/año). Si ya tienes un dominio, dímelo en la conversación y decidimos qué hacer con él.'),
  ('¿Puedo cambiar yo mismo los precios y el horario?',
   'No hace falta. Con el mantenimiento hago yo los pequeños cambios: precios, horarios, una foto o un aviso, hasta 30 minutos al mes. Basta con un SMS, WhatsApp o e-mail; respondo en 2 días laborables. Los cambios mayores los presupuesto aparte, desde 150 zł.'),
  ('¿Y si no me gusta la muestra?',
   'La muestra es gratuita y sin compromiso. Puedes decirme qué cambiar o dejarlo sin pagar nada. Los detalles y el pago los acordamos solo cuando la muestra te guste.'),
  ('¿Cómo funciona el asistente de IA?',
   'Es una ventana de chat en tu web que conoce tus precios, servicios y horarios. Responde a los clientes a cualquier hora, recoge su nombre y teléfono y envía la consulta a tu e-mail. Lo que dice lo acordamos juntos antes de ponerlo en marcha. Cuesta desde 990 zł + 79 zł/mes (la suscripción incluye los costes de IA y los ajustes de las respuestas). La ventana «Preguntas rápidas» en la esquina de jdstudio.pl muestra respuestas preparadas; no es un asistente de IA.'),
  ('¿Cuánto cuesta una automatización?',
   'Depende de si eliges un servicio ya preparado o algo hecho solo para ti. La «Respuesta rápida», ya preparada, cuesta desde 690 zł + 59 zł/mes: la consulta del formulario llega al instante a tu teléfono y el cliente recibe un e-mail que confirma que ha llegado. Una automatización a medida, creada desde cero según tu forma de trabajar, cuesta desde 1 490 zł, y te doy el precio exacto tras una conversación, antes de empezar. Los proyectos más grandes y los agentes de IA llevan presupuesto aparte. Los recordatorios de citas y la gestión automática de correos estarán disponibles próximamente.'),
  ('¿Emites factura?',
   'Emito un recibo (rachunek), no una factura con IVA. Los precios de esta web son finales.'),
  ('¿Están seguros los datos de mis clientes?',
   'Sí. El asistente y las automatizaciones recogen solo los datos realmente necesarios, por ejemplo el nombre y el teléfono para devolver la llamada. Lo configuro todo conforme al RGPD y en tus propias cuentas, así que los datos se quedan contigo. No los vendo ni los comparto con nadie.'),
  ('¿Tengo que saber de tecnología?',
   'No. Lo configuro todo yo y luego te enseño paso a paso cómo usarlo. Si algo no está claro, me llamas o me escribes.'),
  ('¿Y si el asistente de IA responde mal a un cliente?',
   'Antes de ponerlo en marcha acordamos juntos las reglas y las respuestas, y lo probamos con preguntas reales de tus clientes. Si luego hay que corregir algo, lo hago dentro de la suscripción. Cuando el asistente no sabe la respuesta, no se la inventa: pide al cliente que se ponga en contacto contigo.'),
  ]),
}

# Strony główne: 6 najważniejszych pytań (numery z listy FAQ, liczone od 0), automatyzacje i asystent przed stronami. Strona Leszno pokazuje całą listę.
KOLEJNOSC = [7, 6, 9, 0, 1, 8]
def pytania(lang, url):
    it = FAQ[lang]['items']
    return it if 'leszno' in url else [it[i] for i in KOLEJNOSC]

def section(lang, url, contact_href='#kontakt'):
    d = FAQ[lang]
    items = '\n'.join('    <details><summary>%s</summary><p>%s</p></details>' % (html.escape(q, False), html.escape(a, False).replace(' zł', '&nbsp;zł')) for q, a in pytania(lang, url))
    items = re.sub(r'(\d)[ ,](\d{3})', lambda m: m.group(1) + ('&nbsp;' if lang != 'en' else ',') + m.group(2), items)
    return ('<!-- faq:start (generuje _narzedzia/faq/faq.py) -->\n<section id="faq"><div class="wrap">\n'
            '  <p class="kicker">%s</p>\n  <h2>%s</h2>\n  <p class="sub">%s</p>\n  <div class="faq">\n%s\n  </div>\n</div></section>\n<!-- faq:end -->\n'
            % (d['kicker'], d['h2'], d['sub'].replace('Zadzwoń albo napisz', '<a href="%s">Zadzwoń albo napisz</a>' % contact_href)
               .replace('Call or write to me', '<a href="%s">Call or write to me</a>' % contact_href)
               .replace('Llámame o escríbeme', '<a href="%s">Llámame o escríbeme</a>' % contact_href), items))

def schema(lang, url):
    d = FAQ[lang]
    j = {"@context": "https://schema.org", "@type": "FAQPage", "@id": url + "#faq", "inLanguage": lang,
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pytania(lang, url)]}
    return '<!-- faq-schema:start -->\n<script type="application/ld+json">\n' + json.dumps(j, ensure_ascii=False, indent=1) + '\n</script>\n<!-- faq-schema:end -->\n'

CSS = ('/* faq */.kicker{font-size:13px;font-weight:800;letter-spacing:.18em;text-transform:uppercase;color:var(--blue-hi);margin:0 0 10px}'
       '.faq{display:grid;gap:12px;max-width:900px}'
       '.faq details{background:var(--surface);border:1px solid var(--line);border-radius:22px;transition:border-color .2s}'
       '.faq details[open]{border-color:var(--gold-lo)}'
       '.faq summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:18px;padding:20px 24px;font-weight:700;font-size:18px;line-height:1.35}'
       '.faq summary::-webkit-details-marker{display:none}'
       '.faq summary::after{content:"+";flex:none;width:30px;height:30px;border-radius:50%;border:1px solid #4A4A4E;display:grid;place-items:center;font-weight:500;font-size:20px;line-height:1;color:var(--gold-hi);transition:transform .2s}'
       '.faq details[open] summary::after{transform:rotate(45deg)}'
       '.faq summary:hover{color:var(--gold-hi)}'
       '.faq details p{margin:0;padding:0 24px 22px;color:var(--muted);max-width:760px}'
       '@media (max-width:640px){.faq summary{padding:16px 18px;font-size:16px}.faq details p{padding:0 18px 18px}}\n')

def put(t, start, end, new, anchor_before):
    pat = re.compile(re.escape(start) + '.*?' + re.escape(end) + r'\n', re.S)
    if pat.search(t): return pat.sub(lambda m: new, t, 1)
    assert t.count(anchor_before) == 1, anchor_before
    return t.replace(anchor_before, new + anchor_before, 1)

PAGES = [('index.html', 'pl', 'https://jdstudio.pl/', '#kontakt'),
         ('en/index.html', 'en', 'https://jdstudio.pl/en/', '#kontakt'),
         ('es/index.html', 'es', 'https://jdstudio.pl/es/', '#kontakt'),
         ('strony-internetowe-leszno.html', 'pl', 'https://jdstudio.pl/strony-internetowe-leszno', '#kontakt')]
if __name__ == '__main__':
    for fn, lang, url, href in PAGES:
        if not os.path.exists(fn): continue
        t = open(fn, encoding='utf-8').read()
        t = put(t, '<!-- faq:start', '<!-- faq:end -->', section(lang, url, href), '<section id="kontakt">')
        t = put(t, '<!-- faq-schema:start', '<!-- faq-schema:end -->', schema(lang, url), '</head>\n<body')
        if '/* faq */' not in t: t = t.replace('</style>', CSS + '</style>', 1)
        open(fn, 'w', encoding='utf-8').write(t); print('FAQ ->', fn)
