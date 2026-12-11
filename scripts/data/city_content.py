"""Texts of the city pages (block D: Houston; block E: the 8 Valley cities). English and Spanish.

Sources: the handoff's business data, the Markin bio master v3 and general Texas law:
- 2 years to sue for personal injury and wrongful death (Tex. Civ. Prac. & Rem. Code § 16.003).
- Notice to a government entity, generally 6 months, sooner if a city charter says so (Tex. Civ. Prac. & Rem. Code § 101.101).
- 51% rule, modified comparative fault (Tex. Civ. Prac. & Rem. Code ch. 33).
- Minimum auto liability 30/60/25 (Tex. Transp. Code § 601.072).
- Crash reports through TxDOT's Crash Report Online Purchase System.
Local data: only roads, bridges and places that exist. No crash statistics, no case results.
The Spanish is written for the reader (tú), not translated word by word.
"""

# Pages each city section links to. Guides exist in both languages.
GUIDES = {
    'en': {'51': '/resources/texas-51-percent-rule/', 'time': '/resources/how-long-to-file-car-accident-claim-texas/',
           'worth': '/resources/how-much-is-my-car-accident-case-worth-texas/', 'after': '/resources/what-to-do-after-a-car-accident-texas/',
           'adjuster': '/resources/what-not-to-say-insurance-adjuster-texas/', 'um': '/resources/uninsured-motorist-accident-lawyer-texas/',
           'papers': '/resources/injury-claim-texas-without-papers/'},
    'es': {'51': '/es/recursos/regla-51-texas/', 'time': '/es/recursos/cuanto-tiempo-tengo-para-reclamar-choque-texas/',
           'worth': '/es/recursos/cuanto-vale-mi-caso-de-choque-texas/', 'after': '/es/recursos/que-hacer-despues-de-un-choque-en-texas/',
           'adjuster': '/es/recursos/declaracion-grabada-al-seguro-texas/', 'um': '/es/recursos/que-pasa-si-el-otro-conductor-no-tiene-seguro-texas/',
           'papers': '/es/recursos/reclamo-de-lesiones-sin-papeles-texas/'},
}

# H2 titles, in the order of the handoff. {c} = city name (EN) or the Spanish city phrase.
H2 = {
    'en': ['Why Choose Carreras Law Firm for Your {c} Injury Claim?', 'What to Do After an Accident in {c}',
           'Practice Areas in {c}', 'How Much Is My Case Worth?', 'How Much Does a Personal Injury Lawyer Cost?',
           'How Long Do I Have to File a Claim?', 'What If They Say It Was My Fault?', 'Frequently Asked Questions',
           'Tell Us What Happened'],
    'es': ['¿Por qué elegir a Carreras Law Firm para tu caso en {c}?', 'Qué hacer después de un accidente en {c}',
           'Áreas de práctica en {c}', '¿Cuánto vale mi caso?', '¿Cuánto cuesta un abogado de lesiones personales?',
           '¿Cuánto tiempo tengo para reclamar?', '¿Y si dicen que fue mi culpa?', 'Preguntas frecuentes',
           'Cuéntanos qué pasó'],
}


def shared(lang, c, g):
    """Sections that are the same rule for every city, with the city woven in. c = city dict, g = guide links."""
    n = c['name'] if lang == 'en' else c['es_name']
    if lang == 'en':
        return {
            'why': [
                f'<p>Carreras Law Firm is a bilingual personal injury firm based in McAllen, with a second office in Houston. Our founder, attorney '
                f'<a href="/about/markin-carreras/">Markin Carreras</a>, was born in McAllen and has spent his entire career on the side of injured '
                f'people. When you call about a crash or an injury in {n}, you talk directly with our team, not a call center, in English or Spanish.</p>',
                '<ul class="cp-list"><li><strong>Free consultation.</strong> You tell us what happened and we tell you honestly whether you have a case.</li>'
                '<li><strong>No fee unless we win.</strong> You pay nothing up front.</li>'
                '<li><strong>English or Spanish, without an interpreter.</strong> You understand every step of your case in your own language.</li>'
                '<li><strong>Direct access to your attorney.</strong> Questions get answered by the people working on your case.</li>'
                f'<li><strong>Your immigration status does not decide your injury claim.</strong> <a href="{g["papers"]}">Read how injury claims work without papers in Texas</a>.</li></ul>',
            ],
            'after_steps': [
                '<ol class="cp-steps">'
                '<li><strong>Call 911 if anyone is hurt.</strong> Texas law requires drivers to report crashes that cause an injury or a death, and the police report becomes key evidence.</li>'
                '<li><strong>Get medical care the same day.</strong> Some injuries, like whiplash or a concussion, do not hurt right away. A doctor\'s visit also documents the link between the crash and your injury.</li>'
                '<li><strong>Take photos and write things down.</strong> The vehicles, the plates, the street, the traffic signals, your injuries, and the names and phone numbers of witnesses.</li>'
                '<li><strong>Get the other driver\'s insurance information.</strong> Name, policy number and insurance company. If the driver has no insurance, your own policy may still cover you.</li>'
                '<li><strong>Request your crash report.</strong> The Texas Peace Officer\'s Crash Report (CR-3) is available through TxDOT\'s Crash Report Online Purchase System, usually a few days after the crash.</li>'
                f'<li><strong>Do not give a recorded statement to the other driver\'s insurer</strong> before you talk to a lawyer. <a href="{g["adjuster"]}">What not to say to an insurance adjuster</a>.</li>'
                '</ol>'
                f'<p>More detail in our guide: <a href="{g["after"]}">what to do after a car accident in Texas</a>.</p>',
            ],
            'worth': [
                '<p>There is no fixed amount and no honest lawyer can promise one at the first call. What a case is worth depends on how badly you were hurt, '
                'the treatment you need, how your life and work changed, who was at fault, and how much insurance is available. Under Texas law you can claim:</p>',
                '<ul class="cp-list"><li><strong>Economic damages:</strong> past and future medical bills, lost wages, lost earning capacity and property damage.</li>'
                '<li><strong>Non-economic damages:</strong> physical pain, mental anguish, physical impairment and disfigurement.</li>'
                '<li><strong>Exemplary damages:</strong> only in some cases, such as gross negligence, and capped by Texas law.</li></ul>',
                '<p>Insurance limits matter. Texas only requires drivers to carry $30,000 per injured person, $60,000 per crash and $25,000 for property damage. '
                f'When the other driver\'s policy is not enough, your own uninsured or underinsured motorist coverage can help. <a href="{g["worth"]}">How much is my car accident case worth in Texas?</a></p>',
            ],
            'cost': [
                '<p>Nothing up front. We work on contingency: <strong>no fee unless we win</strong>. If there is no recovery, you owe us no attorney fee. '
                'The first consultation is free and has no obligation.</p>',
                '<p>Before you sign anything, we explain the agreement in writing and in your language, so you know exactly how the fee works and what happens with the case costs.</p>',
            ],
            'time': [
                '<p>In Texas you generally have <strong>two years</strong> from the date of the injury to file a personal injury lawsuit, and two years from the date of death in a wrongful death case. '
                'If you miss that deadline, you can lose the right to claim, no matter how strong the case is.</p>',
                '<ul class="cp-list"><li><strong>Claims against a city, a county or the state</strong> usually require a written notice within six months, and some city charters require it sooner.</li>'
                '<li><strong>Injured children:</strong> in most cases the two years start running when they turn 18, but waiting is never a good idea.</li></ul>',
                f'<p>Evidence disappears long before the deadline: video gets erased, vehicles get repaired, witnesses forget. <a href="{g["time"]}">How long do I have to file a car accident claim in Texas?</a></p>',
            ],
            'fault': [
                '<p>Texas follows a modified comparative fault rule, known as the <strong>51% rule</strong>. You can recover compensation as long as you are 50% or less responsible for the accident, '
                'and your recovery is reduced by your share of fault. If you are found 51% or more responsible, you recover nothing.</p>',
                '<p>For example, if your damages are $100,000 and you are found 20% at fault, you can recover $80,000. That is why the insurer tries to raise your percentage of fault, '
                f'and why the evidence from the first days matters so much. <a href="{g["51"]}">The 51% rule in Texas, explained simply</a>.</p>',
            ],
            'faq': [
                (f'Do I need a lawyer after a crash in {n}?',
                 'Not every case needs one, but the other driver\'s insurer has adjusters and lawyers working to pay as little as possible. A free consultation tells you what your case is worth and what to avoid, with no obligation.'),
                ('Do you handle cases in Spanish?',
                 'Yes. Our team works in English and Spanish, and attorney Markin Carreras handles meetings and hearings in Spanish without an interpreter.'),
                ('Can I make an injury claim without papers?',
                 f'In Texas, your immigration status does not decide whether you can claim for an injury someone else caused. <a href="{g["papers"]}">Read our guide</a>.'),
                ('What if the other driver has no insurance?',
                 f'Your own uninsured or underinsured motorist coverage may pay for your injuries. Texas insurers must offer it, and you only lose it if you rejected it in writing. <a href="{g["um"]}">What to do if the other driver has no insurance</a>.'),
            ],
            'cta': [
                f'<p>Tell us what happened in {n}. A lawyer on our team reviews your case, in English or Spanish, and tells you honestly what options you have. Free and with no obligation.</p>',
            ],
        }
    return {
        'why': [
            '<p>Carreras Law Firm es un despacho bilingüe de lesiones personales con sede en McAllen y una segunda oficina en Houston. Nuestro fundador, el abogado '
            '<a href="/es/sobre-nosotros/markin-carreras/">Markin Carreras</a>, nació en McAllen y ha pasado toda su carrera del lado de las personas lesionadas. '
            f'Cuando nos llamas por un choque o una lesión en {n}, hablas directo con nuestro equipo, no con un call center, en español o en inglés.</p>',
            '<ul class="cp-list"><li><strong>Consulta gratis.</strong> Nos cuentas qué pasó y te decimos con honestidad si tienes un caso.</li>'
            '<li><strong>No cobramos si no ganamos.</strong> No pagas nada por adelantado.</li>'
            '<li><strong>En español, sin intérprete.</strong> Entiendes cada paso de tu caso en tu idioma.</li>'
            '<li><strong>Acceso directo a tu abogado.</strong> Tus preguntas las contesta la gente que lleva tu caso.</li>'
            f'<li><strong>Tu estatus migratorio no decide tu reclamo.</strong> <a href="{g["papers"]}">Lee cómo funciona un reclamo por lesiones sin papeles en Texas</a>.</li></ul>',
        ],
        'after_steps': [
            '<ol class="cp-steps">'
            '<li><strong>Llama al 911 si alguien salió lastimado.</strong> En Texas los conductores deben reportar los choques con heridos o muertos, y el reporte de la policía es una prueba clave.</li>'
            '<li><strong>Ve al médico ese mismo día.</strong> Algunas lesiones, como el latigazo o una conmoción, no duelen de inmediato. La consulta también deja constancia de que la lesión viene del choque.</li>'
            '<li><strong>Toma fotos y apunta todo.</strong> Los carros, las placas, la calle, los semáforos, tus lesiones y el nombre y teléfono de los testigos.</li>'
            '<li><strong>Pide los datos del seguro del otro conductor.</strong> Nombre, número de póliza y aseguradora. Si no tiene seguro, tu propia póliza todavía te puede cubrir.</li>'
            '<li><strong>Pide tu reporte del choque.</strong> El reporte de la policía (formulario CR-3) se consigue en el sistema de TxDOT para comprar reportes en línea (Crash Report Online Purchase System), normalmente unos días después.</li>'
            f'<li><strong>No le des una declaración grabada al seguro del otro conductor</strong> antes de hablar con un abogado. <a href="{g["adjuster"]}">Qué no decirle al ajustador</a>.</li>'
            '</ol>'
            f'<p>Más detalle en nuestra guía: <a href="{g["after"]}">qué hacer después de un choque en Texas</a>.</p>',
        ],
        'worth': [
            '<p>No hay una cantidad fija, y ningún abogado honesto te la puede prometer en la primera llamada. Lo que vale tu caso depende de qué tan grave fue la lesión, '
            'el tratamiento que necesitas, cómo cambiaron tu vida y tu trabajo, quién tuvo la culpa y cuánto seguro hay disponible. En Texas puedes reclamar:</p>',
            '<ul class="cp-list"><li><strong>Daños económicos:</strong> cuentas médicas pasadas y futuras, salarios perdidos, capacidad de ganar dinero que perdiste y daños a tu propiedad.</li>'
            '<li><strong>Daños no económicos:</strong> dolor físico, angustia mental, impedimento físico y desfiguración.</li>'
            '<li><strong>Daños ejemplares:</strong> solo en algunos casos, como negligencia grave, y con los límites que pone la ley de Texas.</li></ul>',
            '<p>El seguro disponible pesa mucho. En Texas el mínimo que debe traer un conductor es de $30,000 por persona lesionada, $60,000 por choque y $25,000 por daños a la propiedad. '
            f'Si la póliza del otro conductor no alcanza, tu propia cobertura contra conductores sin seguro o con seguro insuficiente te puede ayudar. <a href="{g["worth"]}">¿Cuánto vale mi caso de choque en Texas?</a></p>',
        ],
        'cost': [
            '<p>Nada por adelantado. Trabajamos por contingencia: <strong>no cobramos si no ganamos</strong>. Si no se recupera dinero, no nos debes honorarios. '
            'La primera consulta es gratis y sin compromiso.</p>',
            '<p>Antes de que firmes algo, te explicamos el acuerdo por escrito y en tu idioma, para que sepas exactamente cómo funcionan los honorarios y qué pasa con los gastos del caso.</p>',
        ],
        'time': [
            '<p>En Texas tienes, por lo general, <strong>dos años</strong> desde el día de la lesión para presentar una demanda por lesiones personales, y dos años desde la muerte en un caso de muerte por negligencia. '
            'Si se pasa ese plazo, puedes perder el derecho a reclamar, aunque tu caso sea muy bueno.</p>',
            '<ul class="cp-list"><li><strong>Reclamos contra una ciudad, un condado o el estado:</strong> normalmente piden un aviso por escrito dentro de seis meses, y algunas ciudades piden menos tiempo.</li>'
            '<li><strong>Menores lesionados:</strong> en la mayoría de los casos los dos años empiezan a contar cuando cumplen 18, pero esperar nunca conviene.</li></ul>',
            f'<p>Las pruebas desaparecen mucho antes del plazo: los videos se borran, los carros se reparan y los testigos olvidan. <a href="{g["time"]}">¿Cuánto tiempo tengo para reclamar un choque en Texas?</a></p>',
        ],
        'fault': [
            '<p>Texas sigue la regla de culpa comparativa modificada, conocida como la <strong>regla del 51%</strong>. Puedes recibir compensación siempre que tu responsabilidad en el accidente sea del 50% o menos, '
            'y lo que recibes se reduce según tu porcentaje de culpa. Si te asignan el 51% o más, no recibes nada.</p>',
            '<p>Por ejemplo, si tus daños suman $100,000 y te asignan el 20% de la culpa, puedes recibir $80,000. Por eso el seguro intenta subir tu porcentaje de culpa, '
            f'y por eso importan tanto las pruebas de los primeros días. <a href="{g["51"]}">La regla del 51% en Texas, explicada simple</a>.</p>',
        ],
        'faq': [
            (f'¿Necesito un abogado después de un choque en {n}?',
             'No todos los casos lo necesitan, pero el seguro del otro conductor tiene ajustadores y abogados trabajando para pagar lo menos posible. Una consulta gratis te dice cuánto vale tu caso y qué evitar, sin compromiso.'),
            ('¿Atienden casos en español?',
             'Sí. Nuestro equipo trabaja en español y en inglés, y el abogado Markin Carreras atiende juntas y audiencias en español sin intérprete.'),
            ('¿Puedo reclamar por una lesión si no tengo papeles?',
             f'En Texas, tu estatus migratorio no decide si puedes reclamar por una lesión que alguien más te causó. <a href="{g["papers"]}">Lee nuestra guía</a>.'),
            ('¿Y si el otro conductor no tiene seguro?',
             f'Tu propia cobertura contra conductores sin seguro o con seguro insuficiente puede pagar tus lesiones. Las aseguradoras de Texas deben ofrecerla, y solo la pierdes si la rechazaste por escrito. <a href="{g["um"]}">Qué hacer si el otro conductor no tiene seguro</a>.'),
        ],
        'cta': [
            f'<p>Cuéntanos qué pasó en {n}. Un abogado de nuestro equipo revisa tu caso, en español o en inglés, y te dice con honestidad qué opciones tienes. Gratis y sin compromiso.</p>',
        ],
    }


# Per-city data. 'county' and the roads are facts; 'intro', 'why_local', 'after_local' and the extra FAQ are written for each city.
CITIES = {
    'houston': {
        'name': 'Houston', 'es_name': 'Houston', 'county': 'Harris County', 'county_es': 'el condado de Harris', 'office': 'houston',
        'en': {
            'intro': 'Hurt in a crash or an accident in Houston? Carreras Law Firm has an office downtown, at 440 Louisiana St., Suite 972, and our founder has spent his career litigating injury cases in Harris County courts. We take your call in English or Spanish, the consultation is free, and you pay no fee unless we win.',
            'why_local': 'Before founding the firm, attorney Markin Carreras litigated personal injury cases in Harris and Montgomery County courts and represented injured children in more than 30 minor-settlement hearings in Harris County district courts. Houston is not new ground for us.',
            'after_local': 'Houston is one of the largest cities in the country, and most of its crashes happen on the freeways that cross it: I-45, I-10, I-69 (US-59), the I-610 Loop and the Sam Houston Tollway (Beltway 8). Depending on where the crash happened, the report may come from the Houston Police Department, the Harris County Sheriff\'s Office, a constable\'s office or the Texas Department of Public Safety. Write down which agency responded; you will need it to request the report.',
            'pa_intro': 'From our Houston office we handle the same personal injury cases we handle in the Rio Grande Valley:',
            'faq': [('Do you have an office in Houston?', 'Yes. Our Houston office is at 440 Louisiana St., Suite 972, Houston, TX 77002, downtown. Call (346) 680-2695 to talk to us; we can also meet by phone, WhatsApp or video call.')],
        },
        'es': {
            'intro': '¿Te lastimaste en un choque o en un accidente en Houston? Carreras Law Firm tiene oficina en el centro, en 440 Louisiana St., Suite 972, y nuestro fundador ha litigado casos de lesiones toda su carrera en las cortes del condado de Harris. Te atendemos en español o en inglés, la consulta es gratis y no cobramos si no ganamos.',
            'why_local': 'Antes de fundar el despacho, el abogado Markin Carreras litigó casos de lesiones personales en las cortes de los condados de Harris y Montgomery, y representó a menores lesionados en más de 30 audiencias de aprobación de acuerdos en las cortes de distrito del condado de Harris. Houston no es terreno nuevo para nosotros.',
            'after_local': 'Houston es una de las ciudades más grandes del país, y la mayoría de sus choques pasan en las autopistas que la cruzan: la I-45, la I-10, la I-69 (US-59), el Loop 610 y el Sam Houston Tollway (Beltway 8). Según dónde haya sido el choque, el reporte lo hace el Departamento de Policía de Houston, la Oficina del Sheriff del condado de Harris, una oficina de constable o el Departamento de Seguridad Pública de Texas. Anota qué corporación llegó; la vas a necesitar para pedir el reporte.',
            'pa_intro': 'Desde nuestra oficina de Houston llevamos los mismos casos de lesiones personales que en el Valle del Río Grande:',
            'faq': [('¿Tienen oficina en Houston?', 'Sí. Nuestra oficina de Houston está en 440 Louisiana St., Suite 972, Houston, TX 77002, en el centro. Llámanos al (346) 680-2695; también podemos atenderte por teléfono, WhatsApp o videollamada.')],
        },
    },
    'brownsville': {
        'name': 'Brownsville', 'es_name': 'Brownsville', 'county': 'Cameron County', 'county_es': 'el condado de Cameron', 'office': 'mcallen',
        'en': {
            'intro': 'Injured in a crash or an accident in Brownsville? Carreras Law Firm represents people hurt across Brownsville and Cameron County, from our main office in McAllen. We take your call in English or Spanish, we review your case for free, and you pay no fee unless we win.',
            'why_local': 'Brownsville sits at the southern tip of Texas, where the expressway, the port and three international bridges bring traffic from both sides of the border into the same streets. We know how these cases work in the Valley because this is where our founder grew up.',
            'after_local': 'In Brownsville, most serious crashes happen on the roads that carry the heaviest traffic: I-69E and US-77/83 through the city, SH-48 toward the Port of Brownsville, SH-4 (Boca Chica Boulevard) and the streets that lead to the Gateway, B&M and Veterans (Los Tomates) international bridges. A crash inside the city is usually reported by the Brownsville Police Department; outside city limits, by the Cameron County Sheriff\'s Office or the Texas Department of Public Safety.',
            'faq': [('What if I was hit near an international bridge?', 'The same Texas rules apply: what matters is who caused the crash and what insurance covers it. If the other driver has Mexican insurance or no valid U.S. coverage, your own uninsured motorist coverage may be the way to get paid. Tell us the details and we review it with you.')],
        },
        'es': {
            'intro': '¿Te lastimaste en un choque o en un accidente en Brownsville? Carreras Law Firm representa a personas lesionadas en Brownsville y todo el condado de Cameron, desde nuestra oficina principal en McAllen. Te atendemos en español o en inglés, revisamos tu caso gratis y no cobramos si no ganamos.',
            'why_local': 'Brownsville está en la punta sur de Texas, donde la autopista, el puerto y tres puentes internacionales juntan en las mismas calles el tráfico de los dos lados de la frontera. Conocemos cómo funcionan estos casos en el Valle porque aquí creció nuestro fundador.',
            'after_local': 'En Brownsville, los choques más graves pasan en las vías con más tráfico: la I-69E y la US-77/83 a lo largo de la ciudad, la SH-48 rumbo al Puerto de Brownsville, la SH-4 (Boca Chica Boulevard) y las calles que llegan a los puentes internacionales Gateway, B&M y Veteranos (Los Tomates). Un choque dentro de la ciudad normalmente lo reporta el Departamento de Policía de Brownsville; fuera de la ciudad, la Oficina del Sheriff del condado de Cameron o el Departamento de Seguridad Pública de Texas.',
            'faq': [('¿Y si me chocaron cerca de un puente internacional?', 'Aplican las mismas reglas de Texas: lo que importa es quién causó el choque y qué seguro lo cubre. Si el otro conductor trae seguro mexicano o no tiene una póliza válida en Estados Unidos, tu propia cobertura contra conductores sin seguro puede ser la forma de cobrar. Cuéntanos los detalles y lo revisamos contigo.')],
        },
    },
}


def _city(name, county, county_es, en_intro_extra, es_intro_extra, why_en, why_es, after_en, after_es, faq_en, faq_es):
    """The intro sentence is the same for every Valley city; the local paragraphs are written for each one."""
    return {
        'name': name, 'es_name': name, 'county': county, 'county_es': county_es, 'office': 'mcallen',
        'en': {'intro': f'Injured in a crash or an accident in {name}? Carreras Law Firm represents people hurt across {name} and {county}, '
                        f'{en_intro_extra} We take your call in English or Spanish, we review your case for free, and you pay no fee unless we win.',
               'why_local': why_en, 'after_local': after_en, 'faq': [faq_en]},
        'es': {'intro': f'¿Te lastimaste en un choque o en un accidente en {name}? Carreras Law Firm representa a personas lesionadas en {name} y todo {county_es}, '
                        f'{es_intro_extra} Te atendemos en español o en inglés, revisamos tu caso gratis y no cobramos si no ganamos.',
               'why_local': why_es, 'after_local': after_es, 'faq': [faq_es]},
    }


_NEAR_EN = 'from our main office in McAllen, a short drive away.'
_NEAR_ES = 'desde nuestra oficina principal en McAllen, a unos minutos de distancia.'
_FAR_EN = 'from our main office in McAllen.'
_FAR_ES = 'desde nuestra oficina principal en McAllen.'

CITIES.update({
    'edinburg': _city(
        'Edinburg', 'Hidalgo County', 'el condado de Hidalgo', _NEAR_EN, _NEAR_ES,
        'Edinburg is the Hidalgo County seat, so many injury lawsuits from across the county are filed and heard at the courthouse here. Our office in McAllen is minutes away, and our founder grew up in this county.',
        'Edinburg es la sede del condado de Hidalgo, así que muchas demandas por lesiones de todo el condado se presentan y se ven en el juzgado de aquí. Nuestra oficina en McAllen está a unos minutos, y nuestro fundador creció en este condado.',
        'In Edinburg, much of the traffic moves along I-69C (US-281), University Drive (SH-107), Closner Boulevard (Business 281), Trenton Road and Monte Cristo Road, and around the University of Texas Rio Grande Valley campus, where students, cyclists and pedestrians share the streets. A crash inside the city is usually reported by the Edinburg Police Department; outside city limits, by the Hidalgo County Sheriff\'s Office or the Texas Department of Public Safety.',
        'En Edinburg, buena parte del tráfico pasa por la I-69C (US-281), University Drive (SH-107), Closner Boulevard (Business 281), Trenton Road y Monte Cristo Road, y alrededor del campus de la Universidad de Texas Rio Grande Valley, donde estudiantes, ciclistas y peatones comparten la calle. Un choque dentro de la ciudad normalmente lo reporta el Departamento de Policía de Edinburg; fuera de la ciudad, la Oficina del Sheriff del condado de Hidalgo o el Departamento de Seguridad Pública de Texas.',
        ('Where would my Edinburg case be filed?', 'It depends on where the crash happened and who is involved, but many injury cases from Hidalgo County are filed in the county or district courts in Edinburg. We explain where your case belongs and handle the filing for you.'),
        ('¿Dónde se presentaría mi caso de Edinburg?', 'Depende de dónde fue el choque y de quiénes están involucrados, pero muchos casos de lesiones del condado de Hidalgo se presentan en las cortes del condado o de distrito en Edinburg. Te explicamos dónde va tu caso y nosotros nos encargamos de presentarlo.')),
    'harlingen': _city(
        'Harlingen', 'Cameron County', 'el condado de Cameron', _FAR_EN, _FAR_ES,
        'Harlingen sits where the two main highways of the Valley meet, and it is home to Valley International Airport. Traffic from Brownsville, McAllen and the coast passes through here every day, and we know how these cases work in the Valley.',
        'Harlingen está donde se cruzan las dos autopistas principales del Valle, y aquí está el aeropuerto Valley International. Todos los días pasa por aquí el tráfico de Brownsville, McAllen y la costa, y conocemos cómo funcionan estos casos en el Valle.',
        'In Harlingen, the busiest roads are I-69E (US-77), which runs north and south through the city, I-2 (US-83), which runs west toward McAllen, the interchange where they meet, and city streets like Tyler Avenue, Ed Carey Drive and FM 509. A crash inside the city is usually reported by the Harlingen Police Department; outside city limits, by the Cameron County Sheriff\'s Office or the Texas Department of Public Safety.',
        'En Harlingen, las vías con más tráfico son la I-69E (US-77), que cruza la ciudad de norte a sur, la I-2 (US-83), que va al oeste rumbo a McAllen, el entronque donde se juntan, y calles como Tyler Avenue, Ed Carey Drive y la FM 509. Un choque dentro de la ciudad normalmente lo reporta el Departamento de Policía de Harlingen; fuera de la ciudad, la Oficina del Sheriff del condado de Cameron o el Departamento de Seguridad Pública de Texas.',
        ('I live in Harlingen. Do I have to go to McAllen?', 'No. We can talk by phone, WhatsApp or video call, and many steps of a case are handled without you traveling. If we need to meet in person, we coordinate it with you.'),
        ('Vivo en Harlingen. ¿Tengo que ir a McAllen?', 'No. Podemos hablar por teléfono, WhatsApp o videollamada, y muchos pasos del caso se hacen sin que tengas que viajar. Si hace falta vernos en persona, lo coordinamos contigo.')),
    'pharr': _city(
        'Pharr', 'Hidalgo County', 'el condado de Hidalgo', _NEAR_EN, _NEAR_ES,
        'Pharr is home to the Pharr-Reynosa International Bridge, one of the main commercial crossings on the Texas border, so 18-wheelers are part of everyday traffic here. Truck cases involve more parties and more insurance, and we know how to identify them.',
        'En Pharr está el Puente Internacional Pharr-Reynosa, uno de los principales cruces comerciales de la frontera de Texas, así que los tráileres son parte del tráfico de todos los días. Los casos con camiones involucran a más partes y más seguros, y sabemos identificarlos.',
        'In Pharr, many crashes happen on I-2 (US-83), at the interchange with I-69C (US-281), on Cage Boulevard and on the roads that carry commercial trucks to and from the Pharr-Reynosa International Bridge. A crash inside the city is usually reported by the Pharr Police Department; outside city limits, by the Hidalgo County Sheriff\'s Office or the Texas Department of Public Safety.',
        'En Pharr, muchos choques pasan en la I-2 (US-83), en el entronque con la I-69C (US-281), en Cage Boulevard y en las vías por donde los camiones de carga van y vienen del Puente Internacional Pharr-Reynosa. Un choque dentro de la ciudad normalmente lo reporta el Departamento de Policía de Pharr; fuera de la ciudad, la Oficina del Sheriff del condado de Hidalgo o el Departamento de Seguridad Pública de Texas.',
        ('What if I was hit by an 18-wheeler near the bridge?', 'A truck crash can involve the driver, the trucking company, the owner of the trailer and the cargo company, each with its own insurance. Federal safety rules for commercial trucks also apply. Call us before you talk to any insurer, so the truck\'s records are preserved.'),
        ('¿Y si me chocó un tráiler cerca del puente?', 'Un choque con tráiler puede involucrar al chofer, a la compañía de transporte, al dueño de la caja y a la empresa de la carga, cada uno con su propio seguro. También aplican reglas federales de seguridad para camiones comerciales. Llámanos antes de hablar con cualquier aseguradora, para que se conserven los registros del camión.')),
    'mission': _city(
        'Mission', 'Hidalgo County', 'el condado de Hidalgo', _NEAR_EN, _NEAR_ES,
        'Mission is McAllen\'s neighbor to the west, minutes from our office. Between the expressway, the Anzalduas International Bridge and the winter visitors who come every year, its streets carry local and border traffic at the same time.',
        'Mission es la ciudad vecina de McAllen al oeste, a unos minutos de nuestra oficina. Entre la autopista, el Puente Internacional Anzalduas y los visitantes de invierno que llegan cada año, sus calles llevan tráfico local y de la frontera al mismo tiempo.',
        'In Mission, the busiest roads are I-2 (US-83), Shary Road, Conway Avenue, Bentsen Road and the roads that lead south to the Anzalduas International Bridge. A crash inside the city is usually reported by the Mission Police Department; outside city limits, by the Hidalgo County Sheriff\'s Office or the Texas Department of Public Safety.',
        'En Mission, las vías con más tráfico son la I-2 (US-83), Shary Road, Conway Avenue, Bentsen Road y las calles que bajan al Puente Internacional Anzalduas. Un choque dentro de la ciudad normalmente lo reporta el Departamento de Policía de Mission; fuera de la ciudad, la Oficina del Sheriff del condado de Hidalgo o el Departamento de Seguridad Pública de Texas.',
        ('What if the driver who hit me lives in Mexico?', 'You can still make a claim in Texas when the crash happened here. What matters is the insurance: if the driver has no valid U.S. policy, your own uninsured motorist coverage may pay. We review your options with you.'),
        ('¿Y si el conductor que me chocó vive en México?', 'Aun así puedes reclamar en Texas si el choque pasó aquí. Lo que importa es el seguro: si el conductor no tiene una póliza válida en Estados Unidos, tu propia cobertura contra conductores sin seguro puede pagar. Revisamos tus opciones contigo.')),
    'weslaco': _city(
        'Weslaco', 'Hidalgo County', 'el condado de Hidalgo', _NEAR_EN, _NEAR_ES,
        'Weslaco sits in the middle of the Valley, along the expressway between McAllen and Harlingen, and close to the Progreso International Bridge. Farm trucks, commuters and border traffic share the same roads, and we know how these cases work here.',
        'Weslaco está en medio del Valle, sobre la autopista entre McAllen y Harlingen, y cerca del Puente Internacional de Progreso. Camiones agrícolas, gente que va al trabajo y tráfico de la frontera comparten las mismas vías, y conocemos cómo funcionan estos casos aquí.',
        'In Weslaco, most traffic moves along I-2 (US-83), Texas Boulevard, International Boulevard (FM 1015), which leads south toward the Progreso International Bridge, and the farm-to-market roads that cross the fields around the city. A crash inside the city is usually reported by the Weslaco Police Department; outside city limits, by the Hidalgo County Sheriff\'s Office or the Texas Department of Public Safety.',
        'En Weslaco, la mayoría del tráfico pasa por la I-2 (US-83), Texas Boulevard, International Boulevard (FM 1015), que baja al Puente Internacional de Progreso, y los caminos rurales (farm-to-market) que cruzan los campos alrededor de la ciudad. Un choque dentro de la ciudad normalmente lo reporta el Departamento de Policía de Weslaco; fuera de la ciudad, la Oficina del Sheriff del condado de Hidalgo o el Departamento de Seguridad Pública de Texas.',
        ('What if I was hurt by a farm truck or equipment on a rural road?', 'The same Texas rules apply: who caused the crash and what insurance covers it. A farm vehicle may be covered by a business policy, not a personal one. Tell us what happened and we look for every policy that may apply.'),
        ('¿Y si me lastimó un camión o una máquina agrícola en un camino rural?', 'Aplican las mismas reglas de Texas: quién causó el choque y qué seguro lo cubre. Un vehículo agrícola puede estar cubierto por una póliza comercial, no personal. Cuéntanos qué pasó y buscamos todas las pólizas que puedan aplicar.')),
    'san-juan': _city(
        'San Juan', 'Hidalgo County', 'el condado de Hidalgo', _NEAR_EN, _NEAR_ES,
        'San Juan sits between Pharr and Alamo, minutes from our office in McAllen. It is home to the Basilica of Our Lady of San Juan del Valle, which brings visitors from across the Valley and from Mexico, so its streets often carry people who do not live here.',
        'San Juan está entre Pharr y Alamo, a unos minutos de nuestra oficina en McAllen. Aquí está la Basílica de Nuestra Señora de San Juan del Valle, que recibe visitantes de todo el Valle y de México, así que por sus calles pasa mucha gente que no vive aquí.',
        'In San Juan, most traffic moves along I-2 (US-83), Business 83, Nebraska Avenue, Raul Longoria Road and the streets around the Basilica. A crash inside the city is usually reported by the San Juan Police Department; outside city limits, by the Hidalgo County Sheriff\'s Office or the Texas Department of Public Safety.',
        'En San Juan, la mayoría del tráfico pasa por la I-2 (US-83), la Business 83, Nebraska Avenue, Raul Longoria Road y las calles alrededor de la Basílica. Un choque dentro de la ciudad normalmente lo reporta el Departamento de Policía de San Juan; fuera de la ciudad, la Oficina del Sheriff del condado de Hidalgo o el Departamento de Seguridad Pública de Texas.',
        ('I was visiting San Juan when I was hurt. Can I still claim?', 'Yes. If the accident happened in Texas, Texas law applies, even if you live somewhere else. We can handle much of the case by phone, WhatsApp or video call.'),
        ('Estaba de visita en San Juan cuando me lastimé. ¿Puedo reclamar?', 'Sí. Si el accidente pasó en Texas, aplica la ley de Texas, aunque vivas en otro lugar. Podemos llevar buena parte del caso por teléfono, WhatsApp o videollamada.')),
    'starbase': _city(
        'Starbase', 'Cameron County', 'el condado de Cameron', _FAR_EN, _FAR_ES,
        'Starbase sits at Boca Chica, on the Gulf coast east of Brownsville. Many people who work there drive in every day from Brownsville and the rest of the Valley, and we know how these cases work in Cameron County.',
        'Starbase está en Boca Chica, en la costa del Golfo al este de Brownsville. Mucha gente que trabaja ahí maneja todos los días desde Brownsville y el resto del Valle, y conocemos cómo funcionan estos casos en el condado de Cameron.',
        'The main road to Starbase is SH-4 (Boca Chica Highway), which runs east from Brownsville through open land to the coast. On a long road with few exits, a crash can leave people waiting for help, so call 911 right away. Crashes on SH-4 outside Brownsville are usually reported by the Texas Department of Public Safety or the Cameron County Sheriff\'s Office.',
        'La vía principal a Starbase es la SH-4 (Boca Chica Highway), que sale de Brownsville hacia el este por terreno abierto hasta la costa. En un camino largo y con pocas salidas, un choque puede dejar a la gente esperando ayuda, así que llama al 911 de inmediato. Los choques en la SH-4 fuera de Brownsville normalmente los reporta el Departamento de Seguridad Pública de Texas o la Oficina del Sheriff del condado de Cameron.',
        ('I was hurt on the way to or from work in Starbase. Is that a workers\' comp case?', 'Usually not: a crash while commuting is generally a car accident claim against the driver who caused it. Some cases are different, for example if you were driving a company vehicle or on a work errand. Tell us the details and we tell you which claim applies.'),
        ('Me lastimé de camino al trabajo en Starbase. ¿Es un caso de compensación laboral?', 'Por lo general no: un choque de camino al trabajo normalmente es un reclamo de accidente de auto contra el conductor que lo causó. Hay casos distintos, por ejemplo si manejabas un vehículo de la empresa o hacías un encargo del trabajo. Cuéntanos los detalles y te decimos qué reclamo aplica.')),
})
