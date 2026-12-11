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
