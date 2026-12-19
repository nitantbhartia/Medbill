"""Spanish guides on why an insurer said no and how to answer it. Machine-drafted translations: need native review.

Each guide translates one English guide (en_slug) and adds no new facts.
"""

NOT_NECESSARY = {
    "slug": "negacion-no-medicamente-necesario",
    "en_slug": "not-medically-necessary-denial",
    "topic": "appeals",
    "title": "Negación por “no ser médicamente necesario”: qué hacer",
    "description": "Qué significa una negación por “no médicamente necesario”, cómo pedir los criterios de su plan, qué reunir y los plazos para apelar y pedir revisión externa.",
    "answer": "Una negación por “no médicamente necesario” quiere decir que su plan de salud decidió que la atención no cumple con su definición de necesidad médica o con sus criterios clínicos. Es una opinión sobre su caso, y usted la puede apelar. Primero pida por escrito los criterios exactos y el razonamiento clínico; luego pida a su médico que responda a cada criterio en la apelación.",
    "body": """
<p class="lead">Una negación (denial) por “no médicamente necesario” (not medically necessary) quiere decir que su plan de salud decidió que la atención que usted recibió, o que necesita, no cumple con su definición de necesidad médica (medical necessity) o con los criterios clínicos que usa. Es una decisión de criterio, y usted la puede cuestionar. Lo primero: pida al plan, por escrito, los criterios exactos que usó y su razonamiento clínico. Después, pida a su médico que responda a esos criterios uno por uno en una apelación (appeal).</p>

<nav class="toc">
    <h2>En esta guía</h2>
    <ol>
        <li><a href="#que-significa">Qué significa “no médicamente necesario”</a></li>
        <li><a href="#sus-derechos">Su derecho a los criterios y a un revisor calificado</a></li>
        <li><a href="#pasos">Qué hacer, paso a paso</a></li>
        <li><a href="#reunir">Qué reunir</a></li>
        <li><a href="#plazos">Plazos y de dónde vienen</a></li>
        <li><a href="#revision-externa">Revisión externa y otros tipos de cobertura</a></li>
    </ol>
</nav>

<h2 id="que-significa">1. Qué significa “no médicamente necesario”</h2>

<p>Cada plan tiene su propia definición de “médicamente necesario”. La encontrará en los documentos de su plan, por lo general en la sección de definiciones del certificado de cobertura (certificate of coverage) o de la descripción resumida del plan (summary plan description). Las palabras cambian de un plan a otro, pero casi siempre preguntan tres cosas: si la atención es adecuada para su condición, si sigue los estándares aceptados de la práctica médica y si no es principalmente por comodidad.</p>

<p>Para aplicar esa definición, muchos planes usan criterios clínicos (clinical criteria) por escrito. Algunos escriben sus propias políticas médicas (medical policies). Otros pagan para usar guías de compañías externas. Estos criterios suelen poner requisitos concretos, por ejemplo:</p>
<ul>
    <li>qué tratamientos tuvo que probar antes,</li>
    <li>qué resultados de pruebas se necesitan,</li>
    <li>qué lugar de atención es el adecuado: hospitalización (inpatient), atención ambulatoria (outpatient) o en casa.</li>
</ul>

<p>En la explicación de beneficios (EOB, Explanation of Benefits), esta negación suele aparecer con el código de motivo 50 (reason code 50). X12, la organización que mantiene la lista de códigos, lo describe como servicios que el pagador no considera una “necesidad médica”. Vea nuestra página sobre el <a href="/denial-codes/co-50/" lang="en" hreflang="en">código CO-50</a> (en inglés) para saber cómo se lee ese código en una EOB.</p>

<p>¿Qué tan común es? KFF estudió los planes de HealthCare.gov en 2023. Entre los planes que dieron un motivo, cerca del 6% de las negaciones dentro de la red (in-network) fueron por necesidad médica. En total, las aseguradoras negaron el 20% de los reclamos dentro de la red, y se apeló menos del 1% de los reclamos negados. Mucha gente nunca le pide al plan que revise su caso otra vez.</p>

<div class="key-takeaway">
    <strong>Lo más importante:</strong> una negación por necesidad médica no dice que la atención no sirve. Por lo general significa que los papeles que vio el plan no coincidían con su lista de requisitos. Su apelación debe mostrar, punto por punto, cómo su caso cumple con esa lista, o por qué esa lista no se ajusta a su caso.
</div>

<h2 id="sus-derechos">2. Su derecho a los criterios y a un revisor calificado</h2>

<p>Para los planes de trabajo, la regla federal de reclamos (<a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener" lang="en">29 CFR 2560.503-1</a>) le da varios derechos muy importantes para este tipo de negación. La mayoría de los planes individuales y de grupo que no son “grandfathered” (planes antiguos que no han cambiado desde antes de la ley ACA) deben seguir las mismas reglas según <a href="https://www.law.cornell.edu/cfr/text/45/147.136" target="_blank" rel="noopener" lang="en">45 CFR 147.136</a>.</p>

<ul>
    <li><strong>Los criterios.</strong> Si el plan se basó en una regla interna, guía, protocolo o criterio parecido, el aviso de negación debe dárselo o decirle que puede pedir una copia gratis (29 CFR 2560.503-1(g)(1)(v)(A)).</li>
    <li><strong>El razonamiento clínico.</strong> Si la negación se basa en necesidad médica, el aviso debe explicar el juicio científico o clínico, aplicando los términos del plan a su situación médica, o decirle que puede pedir esa explicación gratis (29 CFR 2560.503-1(g)(1)(v)(B)).</li>
    <li><strong>Su expediente.</strong> Si lo pide, tiene derecho a ver y a recibir gratis copias de los documentos relacionados con su reclamo (29 CFR 2560.503-1(h)(2)(iii)).</li>
    <li><strong>Un revisor calificado.</strong> Cuando la apelación depende de un juicio médico, el plan debe consultar a un profesional de la salud con la formación y la experiencia adecuadas en esa área de la medicina (29 CFR 2560.503-1(h)(3)(iii)). Esa persona no puede ser la misma que se consultó para la primera negación, ni alguien que trabaje bajo sus órdenes ((h)(3)(v)).</li>
    <li><strong>Los nombres de los expertos.</strong> El plan debe identificar a los expertos médicos que le dieron su opinión (29 CFR 2560.503-1(h)(3)(iv)).</li>
</ul>

<h2 id="pasos">3. Qué hacer, paso a paso</h2>

<ol>
    <li><strong>Lea la negación con cuidado.</strong> Anote el servicio, la fecha, el motivo y la fecha límite para apelar. Si solo tiene la EOB, llame al plan y pida el aviso de negación completo.</li>
    <li><strong>Pida por escrito los criterios y su expediente del reclamo (claim file).</strong> Pida la guía específica que usaron, el razonamiento clínico, las credenciales del revisor y todos los documentos del reclamo. Guarde una copia y anote la fecha en que lo envió.</li>
    <li><strong>Hable con el consultorio de su médico.</strong> Comparta los criterios. Pregunte si el plan recibió todos los expedientes. Muchas negaciones pasan porque las notas, los resultados de pruebas o la lista de tratamientos que se probaron y no funcionaron nunca llegaron al revisor.</li>
    <li><strong>Pregunte por una revisión entre médicos (peer-to-peer).</strong> Muchos planes permiten que el médico que lo atiende hable directamente con el médico revisor del plan. Pregunte en el consultorio si su plan lo ofrece y en cuánto tiempo hay que pedirlo.</li>
    <li><strong>Consiga una carta de necesidad médica (letter of medical necessity).</strong> La carta de su médico debe decir su diagnóstico, qué se probó antes, por qué necesita esta atención ahora y cómo cumple con cada criterio. Nuestra <a href="/guides/letter-of-medical-necessity/" lang="en" hreflang="en">guía de la carta de necesidad médica</a> (en inglés) tiene un modelo.</li>
    <li><strong>Presente la apelación interna (internal appeal) antes de la fecha límite.</strong> Incluya una carta de presentación corta, la carta del médico, los expedientes y cualquier estudio médico o guía que apoye la atención. Pida que le den la decisión por escrito.</li>
    <li><strong>Si la atención es urgente, dígalo.</strong> Pida una apelación acelerada (expedited appeal) y, si su plan lo permite, una revisión externa acelerada (expedited external review) al mismo tiempo.</li>
    <li><strong>Si el plan vuelve a decir que no, pida una revisión externa (external review).</strong> Vea la sección 6.</li>
    <li><strong>Pida al proveedor que ponga la factura en espera (billing hold)</strong> mientras la apelación sigue abierta. Si puede, consiga esa respuesta por escrito.</li>
</ol>

<p>Para el proceso general de apelación, vea <a href="/guides/how-to-appeal-insurance-denial/" lang="en" hreflang="en">cómo apelar la negación de un reclamo de seguro médico</a> (en inglés) y nuestra <a href="/guides/health-insurance-denial-appeal-guide/" lang="en" hreflang="en">guía más completa para apelar negaciones del seguro</a> (en inglés).</p>

<div class="key-takeaway">
    <strong>Lo que hace BillKarma:</strong> suba su carta de negación o su EOB y la revisión gratuita de BillKarma lee el motivo de necesidad médica y los códigos. Le muestra qué significa la negación, su fecha límite para apelar y qué debe reunir. Si quiere, también puede escribir una carta de apelación que usted envía a su nombre. BillKarma no es un bufete de abogados y no actúa como su representante legal. <a href="/es/apelaciones/">Revise su negación gratis</a>.
</div>

<h2 id="reunir">4. Qué reunir</h2>

<ul>
    <li>La carta de negación y la EOB del reclamo</li>
    <li>La definición de necesidad médica de su plan (del certificado de cobertura o de la descripción resumida del plan)</li>
    <li>Los criterios clínicos o la política médica que usó el plan</li>
    <li>Notas del consultorio, resultados de pruebas e imágenes (rayos X, resonancias, etc.) relacionadas con el servicio</li>
    <li>Una lista de los tratamientos que ya probó, con fechas y por qué los dejó</li>
    <li>Una carta de necesidad médica de su médico</li>
    <li>Cualquier guía publicada por asociaciones de especialistas médicos que apoye la atención</li>
    <li>Un registro de llamadas: fecha, nombre de la persona y lo que le dijeron</li>
</ul>

<p>Abajo tiene un punto de partida corto para su carta de presentación. La dejamos en inglés porque el plan la va a leer en inglés. Cambie cada parte entre corchetes:</p>
<ul>
    <li><em lang="en">[PLAN NAME]</em>: el nombre de su plan de salud.</li>
    <li><em lang="en">[YOUR NAME]</em> y <em lang="en">[MEMBER ID]</em>: su nombre y su número de miembro.</li>
    <li><em lang="en">[NUMBER]</em> y <em lang="en">[DATE]</em>: el número de reclamo o de referencia, la fecha del servicio y la fecha de la carta de negación.</li>
    <li><em lang="en">[SERVICE]</em>: el servicio, medicamento o artículo que le negaron.</li>
    <li><em lang="en">[DOCTOR NAME]</em> y <em lang="en">[NAME OF CRITERIA, if known]</em>: el nombre de su médico y, si lo sabe, el nombre de los criterios que usó el plan.</li>
    <li><em lang="en">[ONE OR TWO SENTENCES ON WHY THE CARE IS NEEDED.]</em>: una o dos oraciones, en inglés, sobre por qué necesita la atención.</li>
    <li><em lang="en">[SPECIALTY]</em>: la especialidad médica del caso, por ejemplo <em lang="en">cardiology</em> (cardiología).</li>
    <li><em lang="en">[YOUR SIGNATURE], [DATE], [PHONE OR EMAIL]</em>: su firma, la fecha y su teléfono o correo electrónico.</li>
</ul>

<pre lang="en">
To: [PLAN NAME] Appeals Department
Member: [YOUR NAME], ID [MEMBER ID]
Claim or reference: [NUMBER], date of service [DATE]

I am appealing the decision dated [DATE] that [SERVICE] was not
medically necessary. Enclosed are a letter from [DOCTOR NAME] and
records showing how I meet [NAME OF CRITERIA, if known].
[ONE OR TWO SENTENCES ON WHY THE CARE IS NEEDED.]
Please have this appeal reviewed by a clinician in [SPECIALTY] and
send me the criteria and any new evidence you rely on.

[YOUR SIGNATURE], [DATE], [PHONE OR EMAIL]
</pre>

<p>En español, la carta dice: “Apelo la decisión del [fecha] de que [servicio] no era médicamente necesario. Adjunto una carta de [médico] y expedientes que muestran cómo cumplo con [los criterios]. Pido que un médico de [especialidad] revise esta apelación y que me envíen los criterios y cualquier evidencia nueva que usen.” Para una carta completa, vea nuestra <a href="/es/guias/carta-de-apelacion-necesidad-medica/">carta de apelación por necesidad médica</a>.</p>

<h2 id="plazos">5. Plazos y de dónde vienen</h2>

<ul>
    <li><strong>Para presentar una apelación interna (planes de trabajo):</strong> por lo menos 180 días después de recibir la negación (29 CFR 2560.503-1(h)(3)(i)). Su plan puede darle más tiempo. La mayoría de los planes individuales que no son “grandfathered” siguen la misma regla por 45 CFR 147.136.</li>
    <li><strong>Decisión del plan sobre la apelación, cuando hay un solo nivel de apelación:</strong> 72 horas para atención urgente, 30 días para atención que todavía no ha recibido y 60 días para atención que ya recibió (29 CFR 2560.503-1(i)(2)).</li>
    <li><strong>Para pedir la revisión externa federal:</strong> dentro de los cuatro meses después de recibir la negación interna final (HealthCare.gov; 45 CFR 147.136(d)).</li>
    <li><strong>Decisión de la revisión externa:</strong> a más tardar 45 días en una revisión normal y a más tardar 72 horas en una revisión acelerada (HealthCare.gov).</li>
    <li><strong>Medicare Advantage:</strong> apele dentro de los 65 días desde la fecha del aviso de negación (Medicare.gov).</li>
    <li><strong>Medicare Original:</strong> apele antes de la fecha impresa en su Resumen de Medicare (Medicare Summary Notice) (Medicare.gov).</li>
</ul>

<p>Los plazos y pasos de Medicaid cambian según el estado y según si usted está en un plan de atención administrada (managed care). Use la fecha de su aviso y, si no está clara, llame a la oficina de Medicaid de su estado.</p>

<h2 id="revision-externa">6. Revisión externa y otros tipos de cobertura</h2>

<p>La revisión externa envía su caso a un revisor independiente que no trabaja para el plan. <a href="https://www.healthcare.gov/appeal-insurance-company-decision/external-review/" target="_blank" rel="noopener" lang="en">HealthCare.gov</a> incluye “cualquier negación que tenga que ver con un juicio médico” entre las negaciones que califican, y eso incluye la necesidad médica. Según las reglas federales, la ley obliga a la aseguradora a aceptar la decisión del revisor. Algunos estados tienen su propio proceso para los planes regulados por el estado, y los planes “grandfathered” por lo general están exentos.</p>

<p>Medicare y Medicaid tienen sus propios sistemas de apelación. Los planes Medicare Advantage deben explicarle por escrito cómo apelar. Las reglas de Medicaid cambian según el estado, así que revise su aviso.</p>

<div class="key-takeaway">
    <strong>Lo más importante:</strong> consiga los criterios, complete lo que falte en sus expedientes y presente la apelación antes de la fecha límite. Si la apelación interna no funciona, la revisión externa pone su caso frente a un revisor que no trabaja para el plan.
</div>
""",
    "faqs": [
        ("¿Qué significa “no médicamente necesario” en una negación?", "Significa que un revisor de su plan decidió que la atención no cumplía con la definición de necesidad médica del plan o con los criterios clínicos que usa. Es una opinión sobre su caso, no una regla que diga que el servicio nunca está cubierto. Usted puede pedir los criterios y apelar."),
        ("¿Qué significa CO-50 en mi EOB?", "El código de motivo 50 es el código estándar para servicios que el pagador no consideró una necesidad médica. El grupo CO por lo general asigna la cantidad al proveedor. Aun así, revise si su factura y su EOB coinciden, y pregunte al plan y al proveedor quién debe pagar."),
        ("¿Puedo ver las guías que usó mi plan?", "Sí, en la mayoría de los planes de trabajo y planes individuales. Si el plan se basó en una regla, guía o criterio interno, la negación debe dárselo o decirle que puede pedir una copia gratis. En una negación por necesidad médica, el plan también debe explicar su juicio clínico u ofrecerle esa explicación gratis."),
        ("¿Quién revisa mi apelación de una negación por necesidad médica?", "En los planes de trabajo regulados por la ley ERISA, la persona que decide la apelación debe consultar a un profesional de la salud con la formación y la experiencia adecuadas en esa área de la medicina. Ese profesional no puede ser el mismo que se consultó en la primera negación, ni alguien que trabaje bajo sus órdenes."),
        ("¿Puede un revisor de afuera revisar una negación por necesidad médica?", "En la mayoría de los planes que no son “grandfathered”, sí. Las negaciones que tienen que ver con un juicio médico, incluida la necesidad médica, pueden ir a una revisión externa con un revisor independiente después de terminar la apelación interna del plan. En el proceso federal, por lo general tiene cuatro meses después de la negación final para pedirla."),
    ],
    "sources": [
        ("29 CFR 2560.503-1, Claims procedure (via Cornell LII)", "https://www.law.cornell.edu/cfr/text/29/2560.503-1"),
        ("45 CFR 147.136, Internal claims and appeals and external review processes (via Cornell LII)", "https://www.law.cornell.edu/cfr/text/45/147.136"),
        ("HealthCare.gov: External review", "https://www.healthcare.gov/appeal-insurance-company-decision/external-review/"),
        ("U.S. Department of Labor, EBSA: Filing a Claim for Your Health Benefits", "https://www.dol.gov/agencies/ebsa/about-ebsa/our-activities/resource-center/publications/filing-a-claim-for-your-health-benefits"),
        ("X12: Claim Adjustment Reason Codes", "https://x12.org/codes/claim-adjustment-reason-codes"),
        ("KFF: Claims Denials and Appeals in ACA Marketplace Plans in 2023", "https://www.kff.org/private-insurance/issue-brief/claims-denials-and-appeals-in-aca-marketplace-plans-in-2023/"),
        ("Medicare.gov: Appeals in Medicare health plans", "https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/medicare-health-plans"),
        ("Medicare.gov: Appeals in Original Medicare", "https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/original-medicare"),
    ],
}

PRIOR_AUTH = {
    "slug": "autorizacion-previa-negada",
    "en_slug": "prior-authorization",
    "topic": "appeals",
    "title": "Autorización previa negada: qué es y cómo apelar",
    "description": "¿Le negaron una autorización previa (prior authorization)? Vea por qué pasa, cómo apelar, cuándo pedir una apelación urgente y qué plazos deben cumplir.",
    "answer": "La autorización previa (prior authorization) es el permiso que su seguro debe dar antes de ciertos servicios, medicamentos o procedimientos. Muchas negaciones se deben a papeles incompletos o códigos equivocados y se pueden apelar. Usted puede apelar por su cuenta, pedir una apelación urgente si esperar pone en riesgo su salud y, si la apelación interna falla, pedir una revisión externa independiente.",
    "body": """
<p class="lead">En una <a href="https://www.ama-assn.org/system/files/prior-authorization-survey.pdf" target="_blank" rel="noopener" lang="en">encuesta de 2025 de la Asociación Médica Estadounidense (AMA)</a>, el 26% de los médicos dijo que la autorización previa (prior authorization) había causado un problema grave de salud a un paciente. Aquí le explicamos cómo funciona la autorización previa, por qué la niegan y qué puede hacer usted.</p>

<nav class="toc">
    <h2>En esta guía</h2>
    <ol>
        <li><a href="#que-es">¿Qué es la autorización previa?</a></li>
        <li><a href="#cuando-se-pide">¿Cuándo se necesita?</a></li>
        <li><a href="#como-funciona">Cómo funciona el proceso</a></li>
        <li><a href="#por-que-la-niegan">Por qué la niegan</a></li>
        <li><a href="#como-apelar">Cómo apelar una negación</a></li>
        <li><a href="#urgente">Apelaciones urgentes y atención en curso</a></li>
        <li><a href="#reglas-nuevas">Reglas nuevas de 2024 a 2026</a></li>
    </ol>
</nav>

<h2 id="que-es">¿Qué es la autorización previa?</h2>
<p>La autorización previa (prior authorization o PA) también se llama preautorización (pre-authorization), precertificación (pre-certification) o aprobación previa (pre-approval). Quiere decir que su plan de seguro médico exige que su médico pida permiso antes de que usted reciba ciertos servicios, medicamentos o procedimientos. Sin ese permiso, el seguro puede negarse a pagar y usted puede quedar con la factura completa.</p>
<p>La autorización previa se creó para evitar atención innecesaria o peligrosa. En la práctica, se ha vuelto una forma de controlar gastos que afecta decisiones de atención todos los días. Los servicios que más la necesitan son:</p>
<ul>
    <li>Medicamentos de marca y medicamentos especializados (sobre todo los biológicos)</li>
    <li>Resonancias magnéticas (MRI) y tomografías (CT)</li>
    <li>Cirugías programadas, como reemplazo de articulaciones, cirugía para bajar de peso (bariátrica) y algunas cirugías de columna</li>
    <li>Ingresos al hospital por ciertas enfermedades</li>
    <li>Terapia física, ocupacional y del habla después de las primeras visitas</li>
    <li>Atención médica en casa (home health) y equipo médico duradero (durable medical equipment)</li>
    <li>Algunos tratamientos de salud mental y de uso de sustancias</li>
</ul>

<div class="key-takeaway">
    <strong>Su médico pide la autorización, pero el problema le cae a usted.</strong> Si el consultorio olvida pedirla, o si la niegan y nadie apela, usted puede recibir el servicio y después una factura grande. Antes de cualquier procedimiento programado o receta nueva, confirme siempre si la autorización previa está aprobada.
</div>

<h2 id="cuando-se-pide">¿Cuándo se necesita?</h2>
<p>Su plan publica una lista de los servicios y medicamentos que necesitan autorización previa. Por lo general está en el formulario (formulary, la lista de medicamentos del plan) y en los documentos de políticas médicas, que puede ver en el portal para miembros de su aseguradora. Estos son los casos más comunes:</p>
<table>
    <thead>
        <tr><th>Tipo de servicio</th><th>¿Con qué frecuencia se pide?</th><th>Lo que suele exigir el plan</th></tr>
    </thead>
    <tbody>
        <tr><td>Medicamento de marca que tiene versión genérica</td><td>Siempre</td><td>Sí: primero debe probar el genérico (terapia escalonada o step therapy)</td></tr>
        <tr><td>Medicamento biológico especializado (por ejemplo, Humira o Dupixent)</td><td>Siempre</td><td>Sí: pide pruebas del diagnóstico y muchas veces terapia escalonada</td></tr>
        <tr><td>Resonancia magnética (MRI) o tomografía (CT)</td><td>Muchas veces</td><td>Sí, en la mayoría de los planes: pide una justificación médica</td></tr>
        <tr><td>Cirugía programada (rodilla, hernia)</td><td>Casi siempre</td><td>Sí: pide el diagnóstico y el historial de tratamientos más sencillos que ya probó</td></tr>
        <tr><td>Visita a la sala de emergencias (revisión después de la visita)</td><td>A veces</td><td>El plan puede revisarla después y decir que “no era una emergencia”</td></tr>
        <tr><td>Ingreso al hospital por salud mental</td><td>Muchas veces</td><td>Sí, y puede haber revisión continua (concurrent review), es decir, aprobaciones mientras sigue internado</td></tr>
        <tr><td>Terapia física después de las primeras visitas</td><td>Es común</td><td>Sí: por lo general después de 6 a 12 visitas</td></tr>
    </tbody>
</table>

<div class="key-takeaway">Una primera negación no es la decisión final: usted puede apelar. Si le negaron la autorización previa y su médico cree que el servicio es médicamente necesario, apele. Vea nuestra <a href="/guides/how-to-appeal-an-insurance-denial/" lang="en" hreflang="en">guía para apelar una negación del seguro</a> (en inglés) con los pasos.</div>

<p><strong>Cómo confirmar antes de hacer la cita:</strong> llame al número de servicios para miembros (member services) que aparece en su tarjeta del seguro y pregunte en inglés: <em lang="en">“Does procedure code [CPT code] require prior authorization under my plan?”</em> Quiere decir: “¿El código de procedimiento [código CPT] necesita autorización previa en mi plan?”. El consultorio de su médico también debe revisarlo, pero si usted lo confirma evita sorpresas. Si no tiene el código a la mano, búsquelo en nuestra <a href="/calculator" lang="en" hreflang="en">calculadora</a> (en inglés).</p>

<h2 id="como-funciona">Cómo funciona el proceso</h2>
<p>En el proceso participan varias partes, y puede fallar en varios puntos:</p>
<ol>
    <li><strong>Su médico envía la solicitud.</strong> La manda por el portal de la aseguradora, por fax o por teléfono. Incluye los códigos CPT, los códigos de diagnóstico (ICD-10), notas médicas que muestran la necesidad médica (medical necessity) y, a veces, estudios médicos publicados.</li>
    <li><strong>La aseguradora revisa la solicitud.</strong> Un revisor clínico (muchas veces una enfermera, y si la niegan, un director médico) aplica los criterios clínicos de la aseguradora para decidir si es médicamente necesario. Esos criterios son privados de cada aseguradora y no siempre se comparten con los médicos ni con los pacientes.</li>
    <li><strong>Sale la decisión.</strong> La solicitud se aprueba, se niega o queda pendiente porque piden más información. Una negación (denial) debe decir el motivo y explicar sus derechos de apelación.</li>
    <li><strong>Si la aprueban,</strong> le dan un número de autorización. Por lo general, el servicio debe hacerse dentro de un plazo fijo (de 30 a 180 días, según el plan). Ojo: una autorización aprobada no garantiza el pago. La aseguradora todavía puede negar el reclamo después por otros motivos.</li>
    <li><strong>Si la niegan,</strong> su médico puede presentar una apelación interna (internal appeal), o usted puede apelar directamente como paciente. Usted tiene sus propios derechos de apelación, haga lo que haga su médico.</li>
</ol>

<p><strong>Ejemplo de cómo puede ir un caso: resonancia magnética de la columna lumbar (CPT 72148)</strong></p>
<ul>
    <li><strong>Día 1:</strong> el consultorio envía la solicitud con los códigos de diagnóstico y las notas médicas.</li>
    <li><strong>Día 5:</strong> la aseguradora avisa que necesita más información. Falta: prueba de 6 semanas de tratamiento conservador (tratamientos más sencillos, como terapia física).</li>
    <li><strong>Día 7:</strong> el consultorio envía las notas de terapia física, que muestran 8 semanas de tratamiento previo.</li>
    <li><strong>Día 12:</strong> niegan la autorización. Motivo: “No es médicamente necesario; todavía no se agotó la terapia conservadora”. Esto pasó aunque las 8 semanas de terapia estaban documentadas.</li>
    <li><strong>Día 13:</strong> el paciente presenta una apelación urgente y señala las notas de terapia que ya se habían enviado.</li>
    <li><strong>Día 16:</strong> aprueban la apelación y autorizan la resonancia.</li>
</ul>

<h2 id="por-que-la-niegan">Por qué la niegan</h2>
<p>De las solicitudes de autorización previa que negaron los planes Medicare Advantage, el 13% sí cumplía las reglas de cobertura de Medicare, según un <a href="https://oig.hhs.gov/reports/all/2022/some-medicare-advantage-organization-denials-of-prior-authorization-requests-raise-concerns-about-beneficiary-access-to-medically-necessary-care/" target="_blank" rel="noopener" lang="en">informe de 2022 del Inspector General del HHS</a>. La diferencia entre las negaciones y las apelaciones ganadas muestra lo más importante: muchas negaciones están mal, y muchos pacientes no saben que pueden pelearlas.</p>
<p>Estos son los motivos más comunes:</p>
<table>
    <thead>
        <tr><th>Motivo de la negación</th><th>Qué quiere decir en realidad</th><th>Cómo arreglarlo</th></tr>
    </thead>
    <tbody>
        <tr><td>No es médicamente necesario (not medically necessary)</td><td>No se cumplieron los criterios de la aseguradora. Puede que falten papeles.</td><td>Envíe más notas médicas, cartas de especialistas y estudios publicados</td></tr>
        <tr><td>No completó la terapia escalonada (step therapy)</td><td>Primero debe probar el tratamiento de primera línea</td><td>Documente los tratamientos que ya probó y no funcionaron, o pida una excepción a la terapia escalonada</td></tr>
        <tr><td>El servicio no está cubierto</td><td>Puede ser cierto, o la solicitud pudo tener un código equivocado</td><td>Revise los códigos CPT e ICD y los documentos de cobertura de su plan</td></tr>
        <tr><td>Tipo de proveedor equivocado</td><td>El servicio lo debe hacer otro tipo de especialista</td><td>Confirme que el médico que lo pide tiene la especialidad correcta para ese servicio</td></tr>
        <tr><td>Información incompleta</td><td>Faltaban documentos en la solicitud</td><td>Llame a la aseguradora, pregunte exactamente qué documentos necesita y vuelva a enviar la solicitud</td></tr>
    </tbody>
</table>

<div class="key-takeaway">
    <strong>¿Ya le llegó una factura por un servicio negado?</strong> <a href="/es/escanear/">Súbala a BillKarma</a> y revisamos si los cargos tienen los códigos correctos. Un código equivocado muchas veces es la causa de la negación y una base fuerte para apelar. La revisión está en inglés.
</div>

<h2 id="como-apelar">Cómo apelar una negación de autorización previa</h2>

<h3>Paso 1: Consiga la carta de negación y léala con cuidado</h3>
<p>Su aseguradora debe darle una negación por escrito con el motivo exacto, los criterios clínicos que usó y las instrucciones para apelar. Si solo se la dijeron por teléfono, pida la decisión por escrito antes de hacer cualquier otra cosa.</p>

<h3>Paso 2: Identifique el problema real</h3>
<p>La mayoría de las negaciones caen en dos grupos: (a) errores de trámite que se arreglan rápido, o (b) desacuerdos sobre la necesidad médica, que requieren documentos médicos. Los errores de trámite (un código CPT equivocado, un formulario de autorización que falta o un tipo de proveedor equivocado) muchas veces se resuelven con una llamada. Los desacuerdos sobre la necesidad médica necesitan la ayuda de su médico.</p>

<h3>Paso 3: Presente la apelación interna</h3>
<p>Usted y su médico pueden presentar una apelación interna. Usted tiene derecho a hacerlo por su cuenta: no tiene que esperar a que su médico actúe. Por lo general, la apelación debe incluir:</p>
<ul>
    <li>Una explicación por escrito de por qué usted cree que el servicio es médicamente necesario</li>
    <li>Una carta de su médico que apoye el servicio</li>
    <li>Copias de resultados de pruebas, informes de imágenes o su historial de tratamiento</li>
    <li>Estudios médicos publicados que apoyen el tratamiento (sobre todo si es una terapia nueva)</li>
    <li>Pruebas de los tratamientos que ya probó y no funcionaron (muy importante si la negaron por terapia escalonada)</li>
</ul>

<h3>Paso 4: Pida una revisión entre médicos</h3>
<p>Su médico puede pedir una revisión entre médicos (peer-to-peer): una conversación directa entre su médico y el director médico de la aseguradora que negó la solicitud. Muchas veces es la forma más rápida de cambiar una negación. En la llamada, su médico explica el caso clínico directamente al revisor. En casos complicados, esta revisión tiene mejores resultados que las apelaciones por escrito.</p>

<h3>Paso 5: Revisión externa</h3>
<p>Si niegan la apelación interna, usted tiene derecho a una revisión externa independiente (external review). Una organización independiente, que no es su aseguradora, revisa la negación. Bajo la ley federal, el plan debe cubrir el servicio si el revisor externo lo aprueba. Vea las diferencias en nuestra guía sobre <a href="/es/guias/apelacion-interna-vs-revision-externa/">apelación interna y revisión externa</a>.</p>

<h2 id="urgente">Apelaciones urgentes y atención en curso</h2>
<p>Si esperar el plazo normal de una apelación pondría en grave riesgo su salud o su capacidad de recuperar al máximo sus funciones, usted puede pedir una <strong>apelación urgente (expedited appeal)</strong>. El plan debe responder dentro de 72 horas. Para que la acepten como urgente, por lo general su médico tiene que documentar que el plazo normal es un riesgo para su salud. Vea los pasos en nuestra guía de <a href="/es/guias/apelacion-urgente-seguro-medico/">apelación urgente</a>.</p>
<p>Si la atención ya está ocurriendo (por ejemplo, una hospitalización que el plan quiere cortar a mitad de la estadía por una negación), usted puede apelar esa decisión de atención en curso (concurrent review). En un plan de trabajo, si el plan aprobó un tratamiento continuo y después lo reduce o lo termina antes de tiempo, debe avisarle con suficiente anticipación para que usted pueda apelar y recibir una decisión antes de que se corte el tratamiento (<a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener" lang="en">29 CFR 2560.503-1(f)(2)(ii)(A)</a>). En la mayoría de los planes que no tienen estatus de “grandfathered” (planes antiguos exentos de algunas reglas), la cobertura debe continuar mientras se decide la apelación (<a href="https://www.law.cornell.edu/cfr/text/45/147.136" target="_blank" rel="noopener" lang="en">45 CFR 147.136(b)(2)(iii)</a>).</p>

<div class="key-takeaway">
    <strong>¿Necesita el código CPT de su procedimiento?</strong> Búsquelo en nuestra <a href="/calculator" lang="en" hreflang="en">calculadora gratuita</a> (en inglés). Tener el código CPT exacto es el primer paso para saber si su plan pide autorización previa y cuál sería la tarifa de Medicare.
</div>

<p>La atención de emergencia nunca necesita autorización previa. Bajo la ley federal (incluida la Ley de Cuidado de Salud a Bajo Precio, ACA), los servicios de emergencia deben cubrirse con el costo compartido de la red (in-network), sin importar si el hospital está en la red, y sin pedir autorización previa. Si una aseguradora trata de negar después una emergencia real diciendo que “no era una emergencia”, usted puede apelar con el criterio de la persona prudente (prudent layperson standard): la visita a emergencias era razonable porque una persona común con los mismos síntomas habría creído que necesitaba atención de emergencia. Vea también nuestra guía sobre <a href="/es/guias/emergencia-fuera-de-la-red-negada/">emergencias fuera de la red negadas</a>.</p>

<h2 id="reglas-nuevas">Reglas nuevas de 2024 a 2026</h2>
<p>En los últimos años, el gobierno federal y los estados han puesto reglas más estrictas para la autorización previa:</p>
<table>
    <thead>
        <tr><th>Regla</th><th>Fecha</th><th>Cambio principal</th></tr>
    </thead>
    <tbody>
        <tr><td>Regla final de CMS sobre interoperabilidad y autorización previa (Interoperability and Prior Authorization Final Rule, CMS-0057-F)</td><td>Publicada en enero de 2024; los plazos están vigentes desde enero de 2026</td><td>Los planes Medicare Advantage, Medicaid y CHIP deben responder las solicitudes urgentes dentro de 72 horas y las no urgentes dentro de 7 días calendario. Deben dar el motivo específico de cada negación.</td></tr>
        <tr><td>“Gold carding” (exención para médicos con buen historial)</td><td>Varios estados, de 2022 a 2026</td><td>Varios estados exigen que las aseguradoras liberen de la autorización previa de rutina a los médicos a quienes casi siempre se las aprueban. Averigüe si su estado tiene esta protección.</td></tr>
        <tr><td>Excepciones a la terapia escalonada</td><td>Muchos estados</td><td>Decenas de estados exigen que los planes den una excepción a la terapia escalonada cuando el paciente ya probó sin éxito el medicamento de primera línea, cuando ese medicamento le causaría efectos dañinos o cuando un médico documenta la necesidad médica.</td></tr>
        <tr><td>Transparencia de la autorización previa</td><td>Federal, 2024</td><td>Los planes cubiertos por las reglas federales de CMS, como Medicare Advantage, deben publicar sus criterios de autorización previa, incluyendo qué servicios la necesitan y qué criterios clínicos usan para decidir. Esto no aplica a todos los planes.</td></tr>
    </tbody>
</table>
<p>Para ver los plazos según su tipo de plan, lea <a href="/guides/how-long-does-prior-authorization-take/" lang="en" hreflang="en">cuánto tarda la autorización previa</a> (en inglés).</p>
<p>BillKarma no es un bufete de abogados. Esta guía es información general, no asesoría legal.</p>
""",
    "faqs": [
        ("¿Qué es la autorización previa?", "La autorización previa (prior authorization o PA), también llamada preautorización o precertificación, es un requisito para que su médico consiga la aprobación de su plan de seguro antes de darle un servicio, medicamento o procedimiento específico. Sin ella, su seguro puede negar la cobertura de ese servicio. Es más común para medicamentos de marca, medicamentos especializados, resonancias magnéticas (MRI) y tomografías (CT), cirugías programadas y algunas terapias."),
        ("¿Cuánto tarda la autorización previa?", "Desde el 1 de enero de 2026, los planes Medicare Advantage, Medicaid y CHIP deben decidir las solicitudes no urgentes dentro de 7 días calendario y las urgentes dentro de 72 horas. Los planes de trabajo por lo general tienen hasta 15 días para las solicitudes no urgentes, con una posible extensión de hasta 15 días más, y 72 horas para las urgentes. Las leyes estatales pueden ser más estrictas para los planes que regula el estado."),
        ("¿Por qué niegan la autorización previa con más frecuencia?", "Los motivos más comunes son: el servicio no está cubierto por su plan; la aseguradora exige que primero pruebe un tratamiento más barato (terapia escalonada o step therapy); los documentos enviados no muestran la necesidad médica; el proveedor usó un código equivocado en la solicitud; o el servicio necesitaba una referencia (referral) a un especialista que no se consiguió. Muchas negaciones se deben a errores de trámite y no a problemas reales de cobertura. Siempre apele una negación antes de aceptarla."),
        ("¿Puedo recibir atención de emergencia sin autorización previa?", "Sí. La ley federal exige que los planes de salud cubran la atención de emergencia sin autorización previa. Bajo la Ley No Surprises (No Surprises Act) y la Ley de Cuidado de Salud a Bajo Precio (ACA), las aseguradoras deben cubrir los servicios de emergencia con el costo compartido de la red, aunque el hospital o el proveedor no estén en la red, y sin pedir autorización previa. Pero si después el plan dice que la visita a emergencias no era una emergencia, puede aplicar requisitos de autorización previa de forma retroactiva. Vale la pena pelear eso en una apelación con el criterio de la persona prudente (prudent layperson): una persona común con sus síntomas habría buscado atención de emergencia."),
        ("¿Qué es la terapia escalonada y es legal que la exijan?", "La terapia escalonada (step therapy, también llamada fail-first) exige que el paciente pruebe tratamientos más baratos antes de que el plan autorice el tratamiento preferido. Es legal en la mayoría de los casos, pero muchos estados tienen leyes que limitan cómo se puede aplicar, sobre todo cuando el paciente ya probó tratamientos anteriores sin éxito o cuando el tratamiento le causaría efectos dañinos. Si ya probó un medicamento y no funcionó, documente ese historial y envíelo con su solicitud de autorización previa para pedir una excepción."),
        ("¿Tengo derecho a una apelación urgente si me niegan la autorización previa?", "Sí. Si esperar el plazo normal de una apelación pondría en grave riesgo su salud, usted puede pedir una apelación interna urgente (expedited appeal). El plan debe responder dentro de 72 horas. Si niegan la apelación interna, puede pedir una revisión externa independiente urgente por medio del proceso de revisión externa de su estado, que en la mayoría de las leyes estatales también debe terminar dentro de 72 horas en casos urgentes."),
    ],
    "sources": [
        ("HHS OIG: Medicare Advantage Prior Authorization Denials (2022)", "https://oig.hhs.gov/oei/reports/OEI-09-18-00260.asp"),
        ("AMA: Prior Authorization", "https://www.ama-assn.org/practice-management/prior-authorization"),
        ("CMS: Interoperability and Prior Authorization Final Rule (2024)", "https://www.cms.gov/newsroom/fact-sheets/cms-interoperability-and-prior-authorization-final-rule-cms-0057-f"),
        ("KFF: Medicare Advantage Prior Authorization Determinations in 2024", "https://www.kff.org/medicare/medicare-advantage-insurers-made-nearly-53-million-prior-authorization-determinations-in-2024/"),
        ("CMS: Medicare Managed Care Manual — Appeals and Grievances", "https://www.cms.gov/regulations-and-guidance/guidance/manuals/downloads/bp102c04.pdf"),
    ],
}

SAMPLE_LETTER = {
    "slug": "carta-de-apelacion-necesidad-medica",
    "en_slug": "sample-appeal-letter-medical-necessity",
    "topic": "appeals",
    "title": "Carta de apelación por necesidad médica: modelo y guía",
    "description": "Modelo gratis de carta de apelación para una negación por “no médicamente necesario”: cómo llenarla, qué adjuntar, cómo enviarla y los plazos federales.",
    "answer": "Si su plan negó la atención por “no médicamente necesario”, puede apelar con una carta corta y clara. Use el modelo de esta guía, adjunte una carta de su médico y pida los criterios del plan. Envíela antes de su fecha límite, que en la mayoría de los planes de trabajo e individuales es de por lo menos 180 días desde que recibió la negación.",
    "body": """
<p class="lead">Si su plan de salud negó una atención porque “no es médicamente necesaria” (not medically necessary), usted puede apelar con una carta corta y clara. Abajo encontrará un <strong>modelo general para llenar</strong>: es un punto de partida que usted debe ajustar a su caso, no asesoría legal. Acompáñelo con una carta de su médico, pida los criterios del plan y envíelo antes de su fecha límite. En la mayoría de los planes de trabajo e individuales, esa fecha es de por lo menos <strong>180 días</strong> desde que recibió la negación (denial).</p>

<nav class="toc">
    <h2>En esta guía</h2>
    <ol>
        <li><a href="#que-significa">Qué significa una negación por necesidad médica</a></li>
        <li><a href="#pasos">Antes de escribir: paso a paso</a></li>
        <li><a href="#modelo">La carta de apelación de ejemplo</a></li>
        <li><a href="#adaptar">Cómo adaptarla a su caso</a></li>
        <li><a href="#adjuntar">Qué adjuntar</a></li>
        <li><a href="#enviar">Cómo enviarla y guardar pruebas</a></li>
        <li><a href="#plazos">Plazos y las leyes que los fijan</a></li>
    </ol>
</nav>

<h2 id="que-significa">1. Qué significa una negación por necesidad médica</h2>

<p>Una negación por necesidad médica (medical necessity) quiere decir que el plan decidió que la atención que usted recibió, o que quiere recibir, no cumple con su estándar de lo que se necesita para diagnosticar o tratar su condición. <a href="https://www.healthcare.gov/glossary/medically-necessary/" target="_blank" rel="noopener" lang="en">HealthCare.gov</a> define la atención médicamente necesaria como los servicios que se necesitan para diagnosticar o tratar una enfermedad, lesión, condición o sus síntomas, y que cumplen con los estándares aceptados de la medicina. Cada plan aplica sus propios criterios por escrito. En la explicación de beneficios (EOB, Explanation of Benefits), esta negación suele aparecer como <a href="/denial-codes/co-50/" lang="en" hreflang="en">CO-50</a> (en inglés).</p>

<p>Los planes suelen negar por este motivo cuando los expedientes que recibieron no mostraban lo que piden sus criterios. Por ejemplo: que usted ya probó un tratamiento más barato y no funcionó, un resultado de una prueba o la historia de sus síntomas. Por eso, las apelaciones más fuertes responden punto por punto al motivo que dio el plan. Vea también nuestra guía sobre <a href="/es/guias/negacion-no-medicamente-necesario/">qué hacer ante una negación por “no médicamente necesario”</a>.</p>

<h2 id="pasos">2. Antes de escribir: paso a paso</h2>

<ol>
    <li><strong>Busque su fecha límite</strong> en el aviso de negación y anótela en su calendario.</li>
    <li><strong>Lea el motivo exacto.</strong> En los planes de trabajo, el aviso debe dar el motivo específico, la parte del plan en que se basa, cualquier criterio interno que usaron y, en las negaciones por necesidad médica, una explicación del juicio clínico o una nota de que puede pedirla gratis (<a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener" lang="en">29 CFR 2560.503-1(g)</a>).</li>
    <li><strong>Pida su expediente del reclamo (claim file) y los criterios.</strong> Usted tiene derecho a recibir gratis copias de los documentos relacionados con su reclamo (29 CFR 2560.503-1(h)(2)(iii)).</li>
    <li><strong>Pida a su médico una carta de necesidad médica (letter of medical necessity)</strong> que responda a cada punto de la negación. Vea <a href="/guides/ask-doctor-for-letter-of-medical-necessity/" lang="en" hreflang="en">cómo pedírsela a su médico</a> (en inglés) y el <a href="/guides/letter-of-medical-necessity/" lang="en" hreflang="en">modelo de carta de necesidad médica para el médico</a> (en inglés).</li>
    <li><strong>Llene el modelo de abajo</strong>, adjunte sus pruebas y envíelo de una forma que le deje comprobante.</li>
</ol>

<div class="key-takeaway">
    <strong>Lo más importante:</strong> la información nueva cuenta. En la apelación, el plan debe tomar en cuenta todo lo que usted envíe, aunque no fuera parte de la primera decisión (29 CFR 2560.503-1(h)(2)(iv)). Use la apelación para llenar los huecos que vio el revisor.
</div>

<h2 id="modelo">3. La carta de apelación de ejemplo</h2>

<p><strong>Por qué la carta está en inglés:</strong> la dejamos en inglés, palabra por palabra, porque su aseguradora la va a leer en inglés. Si necesita ayuda en español, puede pedirle a su plan ayuda gratuita con el idioma, como un intérprete o avisos en español.</p>

<p><strong>Modelo general.</strong> Cambie cada parte que está [ENTRE CORCHETES]. Borre cualquier párrafo que no tenga que ver con su caso. La tabla que sigue a la carta explica qué escribir en cada espacio.</p>

<pre lang="en">
[YOUR NAME]
[ADDRESS] | [PHONE] | [EMAIL]

[DATE]

[PLAN NAME] - Appeals Department
[ADDRESS OR FAX NUMBER FROM YOUR DENIAL NOTICE]

Re: Request for internal appeal of medical necessity denial
Member: [YOUR NAME]   Member ID: [ID]   Group no.: [GROUP NO., IF ANY]
Patient (if different): [NAME, DATE OF BIRTH]
Claim / reference no.: [NUMBER]   Date of denial notice: [DATE]
Service denied: [SERVICE, DRUG OR ITEM, WITH CODE IF SHOWN]
Provider: [DOCTOR OR FACILITY NAME]   Date(s) of service: [DATE OR "NOT YET RECEIVED"]

I am writing to appeal your decision dated [DATE] to deny coverage of
[SERVICE] as not medically necessary. I ask that you reverse the denial
and [approve / pay for] this care.

Why this care is medically necessary
My doctor, [NAME, SPECIALTY], has diagnosed [CONDITION] ([ICD-10 CODE IF
KNOWN]). In the enclosed letter, [he/she/they] explains: "[ONE OR TWO
SENTENCES QUOTED FROM YOUR DOCTOR'S LETTER]."

How I meet your criteria
Your denial cites [CRITERIA OR POLICY NAME/NUMBER]. My records show I meet
it:
- [CRITERION 1]: [HOW YOU MEET IT - SEE ENCLOSURE X]
- [CRITERION 2]: [HOW YOU MEET IT - SEE ENCLOSURE Y]
[If the denial said information was missing:] The enclosed [RECORD] supplies
the [MISSING ITEM] your notice said was not provided.

Treatments already tried
- [TREATMENT], [DATES]: [RESULT, e.g. no improvement / side effects]
- [TREATMENT], [DATES]: [RESULT]

Requests
1. Please send me, free of charge, copies of all documents, records and
   other information relevant to my claim, including the specific
   criteria or guideline used and the clinical rationale for the denial.
2. Please have this appeal decided in consultation with a health care
   professional who has appropriate training and experience in
   [SPECIALTY], as required by 29 CFR 2560.503-1(h)(3)(iii), and identify
   any medical experts whose advice you obtained.
3. [IF URGENT:] My doctor states that waiting the standard time could
   seriously jeopardize my life, health or ability to regain maximum
   function. I request an expedited (urgent) appeal.

Enclosures
A. Denial notice dated [DATE]
B. Letter of medical necessity from [DOCTOR], dated [DATE]
C. [OFFICE NOTES / TEST RESULTS / IMAGING], dated [DATES]
D. [PHARMACY OR TREATMENT HISTORY]
E. [ANY CLINICAL GUIDELINE YOUR DOCTOR CITES]

Please send your decision in writing to the address above. If you uphold
the denial, please tell me how to request external review.

Sincerely,
[SIGNATURE]
[PRINTED NAME]
</pre>

<h3>Qué escribir en cada espacio</h3>
<table>
    <thead><tr><th>En la carta dice</th><th>Qué escribir</th></tr></thead>
    <tbody>
        <tr><td lang="en">[YOUR NAME], [ADDRESS], [PHONE], [EMAIL]</td><td>Su nombre, dirección, teléfono y correo electrónico.</td></tr>
        <tr><td lang="en">[DATE]</td><td>La fecha en que envía la carta. En inglés se escribe mes, día y año: por ejemplo, <span lang="en">March 5, 2027</span>.</td></tr>
        <tr><td lang="en">[PLAN NAME] - Appeals Department</td><td>El nombre de su plan de salud. <span lang="en">Appeals Department</span> es el departamento de apelaciones.</td></tr>
        <tr><td lang="en">[ADDRESS OR FAX NUMBER FROM YOUR DENIAL NOTICE]</td><td>La dirección o el número de fax para apelaciones que aparece en su aviso de negación.</td></tr>
        <tr><td lang="en">Member ID: [ID], Group no.: [GROUP NO., IF ANY]</td><td>Su número de miembro y, si tiene, el número de grupo. Los dos están en su tarjeta del seguro.</td></tr>
        <tr><td lang="en">Patient (if different): [NAME, DATE OF BIRTH]</td><td>Si la atención fue para otra persona (por ejemplo, su hijo), su nombre y fecha de nacimiento. Si es usted, borre esta línea.</td></tr>
        <tr><td lang="en">Claim / reference no.: [NUMBER], Date of denial notice: [DATE]</td><td>El número de reclamo o de referencia y la fecha del aviso de negación.</td></tr>
        <tr><td lang="en">Service denied: [SERVICE, DRUG OR ITEM, WITH CODE IF SHOWN]</td><td>El servicio, medicamento o artículo que le negaron, con su código si aparece en el aviso o en la EOB.</td></tr>
        <tr><td lang="en">Provider: [DOCTOR OR FACILITY NAME], Date(s) of service: [DATE OR "NOT YET RECEIVED"]</td><td>El nombre del médico o del centro, y la fecha del servicio. Si todavía no lo ha recibido, deje <span lang="en">“NOT YET RECEIVED”</span> (todavía no lo he recibido).</td></tr>
        <tr><td lang="en">[approve / pay for]</td><td>Deje <span lang="en">approve</span> (aprobar) si todavía no recibe la atención, o <span lang="en">pay for</span> (pagar) si ya la recibió.</td></tr>
        <tr><td lang="en">[NAME, SPECIALTY], [CONDITION], [ICD-10 CODE IF KNOWN]</td><td>El nombre y la especialidad de su médico, su diagnóstico y, si lo sabe, el código de diagnóstico (ICD-10) que aparece en sus papeles médicos.</td></tr>
        <tr><td lang="en">[he/she/they]</td><td>Deje la palabra que corresponde a su médico: <span lang="en">he</span> (él), <span lang="en">she</span> (ella) o <span lang="en">they</span> (neutro).</td></tr>
        <tr><td lang="en">"[ONE OR TWO SENTENCES QUOTED FROM YOUR DOCTOR'S LETTER]"</td><td>Copie, entre comillas, una o dos oraciones de la carta de su médico, tal como están escritas.</td></tr>
        <tr><td lang="en">[CRITERIA OR POLICY NAME/NUMBER], [CRITERION 1], [CRITERION 2]</td><td>El nombre o número del criterio o de la política médica que cita la negación, y cada requisito. Al lado de cada uno, diga cómo lo cumple y en qué documento adjunto (<span lang="en">Enclosure</span>) se ve.</td></tr>
        <tr><td lang="en">[RECORD], [MISSING ITEM]</td><td>Si el aviso dijo que faltaba información: el documento que ahora adjunta y lo que faltaba. Si no, borre esa línea.</td></tr>
        <tr><td lang="en">[TREATMENT], [DATES], [RESULT]</td><td>Cada tratamiento que ya probó, las fechas y el resultado, por ejemplo <span lang="en">no improvement</span> (no mejoró) o <span lang="en">side effects</span> (efectos secundarios).</td></tr>
        <tr><td lang="en">[SPECIALTY]</td><td>La especialidad médica de su caso, por ejemplo <span lang="en">orthopedics</span> (ortopedia).</td></tr>
        <tr><td lang="en">[IF URGENT:]</td><td>Deje el punto 3 solo si su médico dice que esperar el tiempo normal podría poner en grave peligro su vida, su salud o su capacidad de recuperarse. Borre las palabras <span lang="en">[IF URGENT:]</span>. Si no es urgente, borre todo el punto 3.</td></tr>
        <tr><td lang="en">Enclosures A to E</td><td>La lista de documentos que adjunta, con sus fechas. Borre las letras que no use.</td></tr>
        <tr><td lang="en">[SIGNATURE], [PRINTED NAME]</td><td>Su firma y su nombre en letra de molde.</td></tr>
    </tbody>
</table>

<h3>Qué hace cada parte de la carta</h3>
<ul>
    <li><strong>Encabezado y <span lang="en">“Re:”</span>:</strong> dice que es una solicitud de apelación interna (internal appeal) e identifica su reclamo para que el plan lo encuentre rápido.</li>
    <li><strong>Primer párrafo:</strong> dice qué decisión apela y pide que la cambien y que aprueben o paguen la atención.</li>
    <li><strong><span lang="en">Why this care is medically necessary</span></strong> (por qué esta atención es médicamente necesaria): resume el diagnóstico con las palabras de su médico.</li>
    <li><strong><span lang="en">How I meet your criteria</span></strong> (cómo cumplo con sus criterios): responde punto por punto a los requisitos del plan y dice dónde está la prueba de cada uno.</li>
    <li><strong><span lang="en">Treatments already tried</span></strong> (tratamientos que ya probé): muestra lo que ya intentó y por qué no funcionó.</li>
    <li><strong><span lang="en">Requests</span></strong> (solicitudes): pide gratis su expediente y los criterios; pide que un profesional con experiencia en su especialidad decida la apelación, según 29 CFR 2560.503-1(h)(3)(iii), y que le digan qué expertos médicos consultaron; y, si es urgente, pide una apelación acelerada (expedited appeal).</li>
    <li><strong><span lang="en">Enclosures</span></strong> (documentos adjuntos): la lista de lo que envía.</li>
    <li><strong>Cierre:</strong> pide la decisión por escrito y, si mantienen la negación, que le digan cómo pedir una revisión externa (external review).</li>
</ul>

<div class="key-takeaway">
    <strong>Lo que hace BillKarma:</strong> suba su carta de negación o su EOB y la revisión gratuita de BillKarma lee el motivo y los códigos. Le muestra qué significa la negación, su fecha límite para apelar y qué debe reunir. Si quiere, también puede escribir una carta de apelación hecha para su negación, que usted envía a su nombre. BillKarma no es un bufete de abogados y no es su representante legal. <a href="/es/apelaciones/">Revise su negación gratis</a>.
</div>

<h2 id="adaptar">4. Cómo adaptarla a su caso</h2>

<ul>
    <li><strong>Use las mismas palabras del plan.</strong> Si la negación dice que no se documentó una prueba obligatoria de terapia física, su carta debe nombrar ese mismo criterio y señalar el documento que lo demuestra.</li>
    <li><strong>Deje que el médico explique la parte clínica.</strong> Cite una o dos líneas de la carta del médico. Su parte debe ser corta y con hechos.</li>
    <li><strong>Medicare Advantage.</strong> Ponga como título <em lang="en">“Request for reconsideration”</em> (solicitud de reconsideración). Cambie la cita de ERISA por una solicitud de que decida el caso un médico con experiencia adecuada para el servicio (<a href="https://www.ecfr.gov/current/title-42/section-422.590" target="_blank" rel="noopener" lang="en">42 CFR 422.590(h)</a>). Vea nuestra guía para <a href="/es/guias/apelar-negacion-medicare-advantage/">apelar una negación de Medicare Advantage</a>.</li>
    <li><strong>Medicaid.</strong> Las reglas y los formularios cambian según el estado. Si el aviso pide un formulario del plan o del estado, úselo.</li>
    <li><strong>¿Ya recibió la atención?</strong> Borre el párrafo de urgencia. Pida al proveedor que ponga la factura en espera (billing hold) mientras la apelación sigue abierta.</li>
    <li><strong>¿Lo negaron por ser experimental o en investigación (experimental or investigational)?</strong> Ese es otro motivo (código <a href="/denial-codes/co-55/" lang="en" hreflang="en">CO-55</a>, en inglés). Su médico debe citar estudios publicados que apoyen el tratamiento en su situación.</li>
</ul>

<p>Ejemplo (con datos inventados): una negación dice que una resonancia magnética (MRI) no es necesaria porque no se probó primero un tratamiento conservador. En la sección de criterios, la carta pondría las fechas de terapia física y de medicamentos, y adjuntaría las notas de la terapia.</p>

<h2 id="adjuntar">5. Qué adjuntar</h2>

<ul>
    <li>Una copia del aviso de negación o de la EOB</li>
    <li>La carta de necesidad médica de su médico, firmada y con fecha</li>
    <li>Notas del consultorio, resultados de pruebas e informes de imágenes que apoyen los criterios</li>
    <li>Una lista de tratamientos anteriores con fechas y resultados (los registros de la farmacia ayudan)</li>
    <li>Cualquier guía clínica o estudio que cite su médico</li>
    <li>Un formulario de autorización firmado, si otra persona presenta la apelación por usted</li>
</ul>

<p>Numere cada página o ponga una letra a cada documento adjunto para que el revisor lo encuentre. Envíe copias, nunca los originales.</p>

<h2 id="enviar">6. Cómo enviarla y guardar pruebas</h2>

<ul>
    <li><strong>Use la dirección, el fax o el portal que aparece en el aviso de negación.</strong> Si la envía al departamento equivocado, puede perder tiempo.</li>
    <li><strong>Consiga prueba de entrega:</strong> correo certificado con acuse de recibo (certified mail, return receipt), la hoja de confirmación del fax o una captura de pantalla de la confirmación del portal.</li>
    <li><strong>Guarde una copia completa</strong> de lo que envió. <a href="https://www.healthcare.gov/appeal-insurance-company-decision/internal-appeals/" target="_blank" rel="noopener" lang="en">HealthCare.gov</a> recomienda guardar copias de todo y notas de sus llamadas, con nombres y fechas.</li>
    <li><strong>¿Es urgente?</strong> En reclamos de atención urgente, puede pedir una apelación acelerada de palabra o por escrito (29 CFR 2560.503-1(h)(3)(vi)). Llame al plan y luego envíe la carta por fax.</li>
    <li><strong>Haga seguimiento</strong> unos días después para confirmar que el plan la recibió y abrió una apelación.</li>
</ul>

<h2 id="plazos">7. Plazos y las leyes que los fijan</h2>

<ul>
    <li><strong>Para presentar una apelación interna (planes de trabajo):</strong> por lo menos 180 días después de recibir la negación (29 CFR 2560.503-1(h)(3)(i)). La mayoría de los planes individuales y de grupo que no son “grandfathered” (planes antiguos que no han cambiado desde antes de la ley ACA) siguen las mismas reglas (<a href="https://www.law.cornell.edu/cfr/text/45/147.136" target="_blank" rel="noopener" lang="en">45 CFR 147.136(b)</a>).</li>
    <li><strong>Decisión del plan sobre la apelación</strong> (cuando hay un solo nivel de apelación): 72 horas para atención urgente, 30 días para atención que todavía no ha recibido y 60 días para atención que ya recibió (29 CFR 2560.503-1(i)(2)).</li>
    <li><strong>Revisión externa:</strong> en el proceso federal, pídala dentro de los cuatro meses después de recibir la negación final (45 CFR 147.136(d)(2)). <a href="https://www.healthcare.gov/appeal-insurance-company-decision/external-review/" target="_blank" rel="noopener" lang="en">HealthCare.gov</a> dice que las decisiones normales llegan en 45 días y las urgentes en 72 horas, y que su aseguradora debe aceptar la decisión del revisor.</li>
    <li><strong>Reconsideración de Medicare Advantage:</strong> 65 días desde la fecha del aviso, según <a href="https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/medicare-health-plans" target="_blank" rel="noopener" lang="en">Medicare.gov</a>.</li>
</ul>

<div class="key-takeaway">
    <strong>Lo más importante:</strong> si el plan mantiene la negación, por lo general todavía no se acaba el proceso. Busque en su aviso de negación final cómo pedir una revisión externa. <a href="https://www.kff.org/private-insurance/issue-brief/claims-denials-and-appeals-in-aca-marketplace-plans-in-2023/" target="_blank" rel="noopener" lang="en">KFF</a> encontró que en 2023 los afiliados de HealthCare.gov apelaron menos del 1% de los reclamos negados dentro de la red. Para más información, vea nuestra <a href="/guides/how-to-appeal-insurance-denial/" lang="en" hreflang="en">guía paso a paso para apelar</a> (en inglés) y, para errores de facturación, nuestras <a href="/guides/medical-bill-dispute-letter/" lang="en" hreflang="en">cartas para disputar facturas médicas</a> (en inglés).
</div>
""",
    "faqs": [
        ("¿Qué debe incluir una carta de apelación por necesidad médica?", "Su nombre, número de miembro y número de reclamo o de referencia; el servicio que le negaron; una petición clara de que cambien la decisión; por qué la atención es médicamente necesaria, con las palabras de su médico; cómo cumple con los criterios del propio plan; los tratamientos que ya probó; y una lista de lo que adjunta. También puede pedir los criterios del plan y su expediente del reclamo."),
        ("¿Debo enviar la apelación yo o mi médico?", "Las dos opciones pueden funcionar. Puede enviarla a su nombre con la carta de su médico adjunta. Su médico u otra persona también pueden presentarla por usted, pero HealthCare.gov dice que por lo general tendrá que firmar un formulario que los autorice. Revise en su aviso de negación las reglas de su plan."),
        ("¿Cuánto tiempo tengo para enviar una apelación por necesidad médica?", "En la mayoría de los planes de trabajo e individuales, las reglas federales le dan por lo menos 180 días después de recibir la negación. En Medicare Advantage, Medicare.gov dice que tiene 65 días desde la fecha del aviso. Los plazos de Medicaid cambian según el estado. Su carta de negación dice la fecha límite exacta."),
        ("¿Puedo preguntar quién revisó mi apelación?", "Sí, en los planes que siguen la regla federal de reclamos. En la apelación de una negación basada en un juicio médico, el plan debe consultar a un profesional de la salud con la formación y la experiencia adecuadas en esa área, y debe identificar a los expertos médicos que le dieron su opinión."),
        ("¿Este modelo es asesoría legal?", "No. BillKarma no es un bufete de abogados. Esta guía es información general, no asesoría legal. El modelo es un punto de partida general que usted debe ajustar a su situación. Cambie cada parte entre corchetes, borre lo que no aplique y siga las instrucciones de su propio aviso de negación. En casos complicados o de mucho dinero, piense en hablar con el programa de asistencia al consumidor de su estado, con una organización de asistencia legal o con un abogado."),
    ],
    "sources": [
        ("29 CFR 2560.503-1, Claims procedure (via Cornell LII)", "https://www.law.cornell.edu/cfr/text/29/2560.503-1"),
        ("45 CFR 147.136, Internal claims and appeals and external review processes (via Cornell LII)", "https://www.law.cornell.edu/cfr/text/45/147.136"),
        ("HealthCare.gov: Internal appeals", "https://www.healthcare.gov/appeal-insurance-company-decision/internal-appeals/"),
        ("HealthCare.gov: External review", "https://www.healthcare.gov/appeal-insurance-company-decision/external-review/"),
        ("HealthCare.gov: Medically necessary (glossary)", "https://www.healthcare.gov/glossary/medically-necessary/"),
        ("Medicare.gov: Appeals in Medicare health plans", "https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/medicare-health-plans"),
        ("eCFR: 42 CFR 422.590, Timeframes and responsibility for reconsiderations", "https://www.ecfr.gov/current/title-42/section-422.590"),
        ("KFF: Claims Denials and Appeals in ACA Marketplace Plans in 2023", "https://www.kff.org/private-insurance/issue-brief/claims-denials-and-appeals-in-aca-marketplace-plans-in-2023/"),
    ],
}

ER_OUT_OF_NETWORK = {
    "slug": "emergencia-fuera-de-la-red-negada",
    "en_slug": "emergency-claim-denied-out-of-network",
    "topic": "appeals",
    "title": "¿Le negaron la emergencia o la pagaron fuera de la red?",
    "description": "¿Su seguro negó una visita a emergencias por falta de autorización previa o la pagó como fuera de la red? Qué dicen las reglas federales y cómo apelar.",
    "answer": "Para la mayoría de los planes de salud privados, las reglas federales dicen que los servicios de emergencia se cubren sin autorización previa y con el costo compartido de la red, aunque el hospital o el médico estén fuera de la red. Llame a su plan, cite la regla (45 CFR 149.110) y pida que vuelvan a procesar el reclamo. Si no lo hacen, presente una apelación por escrito.",
    "body": """
<p class="lead">Mire la explicación de beneficios (EOB, Explanation of Benefits) de su visita a la sala de emergencias. ¿Dice que la negaron por “falta de autorización previa” (no prior authorization)? ¿Dice que el proveedor está fuera de la red (out-of-network)? ¿Le cobran el costo compartido (cost sharing) de fuera de la red? Si es así, es posible que el plan haya procesado mal el reclamo (claim). Para la mayoría de los planes de salud privados, las reglas federales dicen que los servicios de emergencia se cubren sin aprobación previa y con el costo compartido de la red, aunque el hospital o el médico estén fuera de la red. Su primer paso: llame al plan, cite la regla y pida que vuelvan a procesar el reclamo. Si no lo hacen, presente una apelación por escrito.</p>

<nav class="toc">
    <h2>En esta guía</h2>
    <ol>
        <li><a href="#como-se-ve">Cómo se ve un reclamo de emergencia mal procesado</a></li>
        <li><a href="#reglas">Qué exigen las reglas federales</a></li>
        <li><a href="#pasos">Qué hacer, paso a paso</a></li>
        <li><a href="#reunir">Qué reunir</a></li>
        <li><a href="#plazos">Plazos y su base legal</a></li>
        <li><a href="#otra-cobertura">Medicare, Medicaid y otros tipos de cobertura</a></li>
        <li><a href="#ayuda">Dónde conseguir ayuda</a></li>
    </ol>
</nav>

<h2 id="como-se-ve">1. Cómo se ve un reclamo de emergencia mal procesado</h2>
<p>Esta guía trata de cómo su aseguradora leyó y pagó el reclamo. No trata de si la visita fue de verdad una emergencia. Si el plan dice que su visita no fue una emergencia, lea mejor nuestra guía sobre una <a href="/guides/er-visit-denied-not-emergency/" lang="en" hreflang="en">visita a emergencias negada porque “no era emergencia”</a> (en inglés).</p>
<p>Revise la EOB de la visita a emergencias. Fíjese si aparece alguna de estas cosas:</p>
<ul>
    <li><strong>Una negación (denial) por autorización previa (prior authorization).</strong> La EOB puede mostrar el código <a href="/denial-codes/co-197/" lang="en" hreflang="en">CO-197</a> (en inglés), que significa que falta la precertificación o la autorización, o decir <em lang="en">“no authorization on file”</em> (no hay autorización en el expediente).</li>
    <li><strong>Una negación por estar fuera de la red.</strong> La EOB puede mostrar el código <a href="/denial-codes/co-242/" lang="en" hreflang="en">CO-242</a> (en inglés), que significa que los servicios no los dio un proveedor de la red o de atención primaria, o una nota que dice que el proveedor no está en su red.</li>
    <li><strong>Costo compartido de fuera de la red.</strong> Pagaron el reclamo, pero su coseguro (coinsurance) es la tarifa más alta de fuera de la red, o la cantidad se sumó a su deducible (deductible) de fuera de la red.</li>
    <li><strong>Trato distinto para facturas distintas.</strong> La factura del hospital se procesó dentro de la red, pero las facturas del médico de emergencias, del radiólogo u otros profesionales se procesaron como fuera de la red.</li>
</ul>
<p>¿No sabe qué significan los códigos? Nuestra guía de <a href="/guides/eob-denial-codes-explained/" lang="en" hreflang="en">códigos de negación en la EOB</a> (en inglés) explica cómo leer cada línea.</p>
<div class="key-takeaway"><strong>Lo más importante:</strong> en una visita de emergencia, “no hay autorización previa” y “fuera de la red” por lo general no son razones válidas para que un plan de salud privado niegue el reclamo o le cobre más. Trate esas líneas de la EOB como algo que debe cuestionar antes de pagar.</div>

<h2 id="reglas">2. Qué exigen las reglas federales</h2>
<p>Las reglas de la ley No Surprises Act (la ley federal contra las facturas sorpresa) para la atención de emergencia están en 45 CFR 149.110. El Departamento de Trabajo (Department of Labor) tiene la misma regla para los planes de trabajo en 29 CFR 2590.716-4. Si un plan privado, de grupo o individual, cubre algún beneficio de sala de emergencias, debe cubrir los servicios de emergencia así:</p>
<ul>
    <li><strong>Sin autorización previa.</strong> La cobertura se debe dar “sin necesidad de ninguna decisión de autorización previa, aunque los servicios se presten fuera de la red” (149.110(b)(1)). En inglés, la regla dice: <em lang="en">“without the need for any prior authorization determination, even if the services are provided on an out-of-network basis.”</em></li>
    <li><strong>No importa si el proveedor está en la red.</strong> La cobertura aplica esté o no esté el proveedor o el centro de emergencias en su red (149.110(b)(2)).</li>
    <li><strong>Sin trámites extra.</strong> El plan no puede poner reglas administrativas más estrictas para la atención de emergencia fuera de la red que para la de dentro de la red (149.110(b)(3)(i)).</li>
    <li><strong>Costo compartido de la red.</strong> Su copago (copay), coseguro o deducible no puede ser más alto que si el proveedor estuviera en la red (149.110(b)(3)(ii)).</li>
    <li><strong>Deducible y máximo de la red.</strong> Lo que usted paga debe sumarse a su deducible de la red y a su máximo de gastos de bolsillo (out-of-pocket maximum) de la red (149.110(b)(3)(v)).</li>
    <li><strong>No solo por el código de diagnóstico.</strong> El plan no puede decidir qué cuenta como emergencia solo por los códigos de diagnóstico (149.110(b)(4)).</li>
</ul>
<p>La regla también cubre la atención de emergencia en un departamento de emergencias independiente (independent freestanding emergency department), es decir, uno que no está dentro de un hospital. CMS lo resume así: a usted no le pueden cobrar por servicios médicos de emergencia más que el costo compartido de la red. Para ver todo lo que cubre la ley, lea nuestra guía sobre <a href="/es/guias/ley-no-surprises-facturas-sorpresa/">la ley No Surprises Act</a>.</p>
<p>Un límite que debe conocer: estas reglas controlan cómo el plan procesa el reclamo y cuánto paga usted. Las disputas entre el plan y el proveedor fuera de la red sobre cuánto se le paga al proveedor son aparte. Nuestra guía sobre <a href="/guides/insurers-not-paying-er-bills-no-surprises-act/" lang="en" hreflang="en">aseguradoras que no pagan las facturas de emergencias</a> (en inglés) explica esa pelea.</p>

<h2 id="pasos">3. Qué hacer, paso a paso</h2>
<ol>
    <li><strong>Espere antes de pagar la cantidad en disputa.</strong> Dígale al hospital y a la oficina de facturación de cada médico que usted está disputando cómo su plan procesó el reclamo. Pídales que pongan en pausa el cobro de esas líneas. Anote la fecha y el nombre de la persona con quien habló.</li>
    <li><strong>Llame al plan y pida que vuelvan a procesar el reclamo.</strong> Diga que el reclamo es por servicios de emergencia y que se debe procesar según las reglas de la No Surprises Act en 45 CFR 149.110: sin autorización previa y con el costo compartido de la red. En inglés puede decir: <em lang="en">“This claim is for emergency services. Please reprocess it under 45 CFR 149.110, with no prior authorization and in-network cost sharing.”</em> Quiere decir: “Este reclamo es por servicios de emergencia. Por favor, vuelvan a procesarlo según 45 CFR 149.110, sin autorización previa y con el costo compartido de la red.” Pida un número de referencia (reference number). A veces el plan corrige así un error de códigos sin necesidad de una apelación formal.</li>
    <li><strong>Pida por escrito la razón de la negación.</strong> Pida la razón específica, la regla del plan en la que se basó y una copia gratis de todos los documentos que tengan que ver con el reclamo. Los planes de trabajo tienen que dárselos si usted los pide (29 CFR 2560.503-1(h)(2)(iii)).</li>
    <li><strong>Presente una apelación interna (internal appeal) por escrito.</strong> No dependa solo de la llamada. En la carta, nombre cada línea de la EOB que disputa, el código que aparece y la regla que no se cumple. Adjunte los registros de emergencias que muestran que usted llegó con síntomas de emergencia.</li>
    <li><strong>Revise cada factura de la visita.</strong> El hospital, el médico de emergencias, las imágenes (como radiografías) y el laboratorio pueden mandar cada uno su propio reclamo. Todos deben recibir el mismo trato de emergencia. Apele cada uno que esté mal.</li>
    <li><strong>Pida una revisión externa (external review) si el plan dice que no.</strong> La mayoría de los planes que no son planes antiguos con “derechos adquiridos” (non-grandfathered) deben ofrecer una revisión independiente, y esa revisión cubre las protecciones contra facturas sorpresa y de costo compartido (45 CFR 147.136(d)(1)(i)(B)). Vea <a href="/es/guias/apelacion-interna-vs-revision-externa/">la diferencia entre apelación interna y revisión externa</a>.</li>
    <li><strong>Presente una queja al mismo tiempo.</strong> Llame al No Surprises Help Desk o al departamento de seguros de su estado (vea la sección 7). Una queja no reemplaza su apelación, así que siga con las dos.</li>
</ol>

<h3>Carta de apelación de ejemplo</h3>
<p>El plan lee las apelaciones en inglés, así que el ejemplo está en inglés. Es un punto de partida general: cámbielo para que corresponda a su reclamo. Reemplace lo que está entre corchetes:</p>
<ul>
    <li><strong>[PLAN NAME]:</strong> el nombre de su plan. <strong>[YOUR NAME]</strong> y <strong>[MEMBER ID]:</strong> su nombre y su número de miembro.</li>
    <li><strong>[CLAIM NUMBER], [DATE], [PROVIDER NAME]:</strong> el número de reclamo, la fecha del servicio y el nombre del proveedor, como aparecen en la EOB.</li>
    <li><strong>[EOB DATE]</strong> y <strong>[CODE OR REASON]:</strong> la fecha de la EOB y el código o la razón que aparece, por ejemplo “no authorization” o el coseguro de fuera de la red con la cantidad.</li>
    <li><strong>[HOSPITAL NAME]:</strong> el hospital donde lo atendieron. Si su plan es de trabajo, cite también 29 CFR 2590.716-4.</li>
    <li><strong>Enclosed:</strong> la lista de lo que adjunta (registros de emergencias, EOB, facturas). Al final, su firma, la fecha y su teléfono o correo electrónico.</li>
</ul>
<pre lang="en">
To: [PLAN NAME] Appeals
Member: [YOUR NAME], ID [MEMBER ID]
Claim: [CLAIM NUMBER], date of service [DATE], [PROVIDER NAME]

I am appealing how this emergency claim was processed. My EOB dated
[EOB DATE] shows [CODE OR REASON, e.g. "no authorization" / out-of-network
coinsurance of [AMOUNT]].

These were emergency services at [HOSPITAL NAME] emergency department.
Under 45 CFR 149.110 [or 29 CFR 2590.716-4 for job-based plans], the plan
must cover emergency services without prior authorization, regardless of
network status, with cost sharing no higher than in network, counted toward
my in-network deductible and out-of-pocket maximum.

Please reprocess this claim on that basis and send me a corrected EOB.
Enclosed: [ER RECORDS, EOB, BILLS].

[YOUR SIGNATURE], [DATE], [PHONE OR EMAIL]
</pre>

<div class="guide-cta-inline">
    <h3>Lo que hace BillKarma</h3>
    <p>Suba su carta de negación o su EOB de emergencias. La revisión gratuita de BillKarma lee la razón y los códigos, y le muestra qué significa la negación, su fecha límite para apelar y qué debe reunir. Si usted quiere, también puede escribir una carta de apelación que usted envía a su propio nombre. BillKarma no es un bufete de abogados y no actúa como su representante legal. Esta guía es información general, no asesoría legal.</p>
    <a href="/es/apelaciones/">Revisar mi negación gratis</a>
</div>

<h2 id="reunir">4. Qué reunir</h2>
<ul>
    <li>Cada EOB de la visita (hospital, médico de emergencias, imágenes, laboratorio).</li>
    <li>Cada factura de la visita, con una lista detallada de los cargos del hospital (itemized bill). Nuestra <a href="/guides/out-of-network-emergency-room-bill/" lang="en" hreflang="en">guía sobre facturas de emergencias fuera de la red</a> (en inglés) explica qué revisar en las facturas mismas.</li>
    <li>Los registros de emergencias: las notas de triaje (triage), sus síntomas al llegar y el resumen de alta.</li>
    <li>El resumen de beneficios (summary of benefits) de su plan, que muestra el costo compartido de emergencias dentro de la red.</li>
    <li>Los totales de su deducible y de sus gastos de bolsillo en el sitio web del plan, para comprobar qué se sumó.</li>
    <li>Notas de cada llamada: fecha, nombre y número de referencia.</li>
    <li>Cualquier carta de negación, y la razón por escrito del plan si la pidió.</li>
</ul>

<h2 id="plazos">5. Plazos y su base legal</h2>
<ul>
    <li><strong>Primera decisión del plan sobre un reclamo de emergencia fuera de la red:</strong> el plan debe decidir si cubre el servicio y enviarle al proveedor un pago inicial o un aviso de negación dentro de los 30 días calendario después de recibir la factura (45 CFR 149.110(b)(3)(iv)(A)).</li>
    <li><strong>Su apelación interna:</strong> tiene por lo menos 180 días después de recibir el aviso de negación (29 CFR 2560.503-1(h)(3)(i), que se aplica a los planes sin derechos adquiridos por 45 CFR 147.136(b)). Su plan puede darle más tiempo; revise la carta.</li>
    <li><strong>Decisión del plan sobre la apelación:</strong> si hay un solo nivel de apelación, a más tardar 60 días para atención que ya recibió, y 72 horas para una apelación de atención urgente (29 CFR 2560.503-1(i)(2)).</li>
    <li><strong>Solicitud de revisión externa:</strong> dentro de los cuatro meses después de recibir la negación final, en el proceso federal (45 CFR 147.136(d)(2)(i)). Los procesos estatales deben dar por lo menos cuatro meses (147.136(c)(2)(vi)).</li>
    <li><strong>Decisión de la revisión externa:</strong> no más de 45 días después de que el revisor reciba una solicitud normal, y no más de 72 horas si es rápida (45 CFR 147.136).</li>
</ul>
<div class="key-takeaway"><strong>Lo más importante:</strong> el plazo para apelar empieza cuando usted recibe la negación, no cuando termina de discutir por teléfono. Presente la apelación por escrito pronto, y siga llamando.</div>

<h2 id="otra-cobertura">6. Medicare, Medicaid y otros tipos de cobertura</h2>
<p>Las reglas de arriba aplican a los planes de salud privados, de grupo e individuales. Otros tipos de cobertura funcionan diferente:</p>
<ul>
    <li><strong>Medicare Advantage.</strong> Otra regla dice que el plan es responsable de pagar los servicios de emergencia, sean dentro o fuera de la red del plan, y “haya o no haya autorización previa” (<em lang="en">“regardless of whether there is prior authorization”</em>, 42 CFR 422.113(b)(2)). Apele con el proceso de reconsideración del plan. Vea <a href="/es/guias/apelar-negacion-medicare-advantage/">cómo apelar una negación de Medicare Advantage</a>.</li>
    <li><strong>Medicare Original.</strong> No tiene redes, así que no hay negaciones por red de la misma manera. Apele antes de la fecha que aparece en su Resumen de Medicare (Medicare Summary Notice).</li>
    <li><strong>Medicaid.</strong> La cobertura de emergencias, los pasos para apelar y los plazos cambian según el estado y el plan de atención administrada (managed care). Revise el aviso de su plan y consulte con la agencia de Medicaid de su estado.</li>
</ul>

<h2 id="ayuda">7. Dónde conseguir ayuda</h2>
<ul>
    <li><strong>No Surprises Help Desk</strong> (línea de ayuda federal): llame al <strong>1-800-985-3059</strong> o presente una queja en <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener" lang="en">cms.gov/nosurprises</a>. Según CMS, atienden por teléfono los 7 días de la semana.</li>
    <li><strong>El departamento de seguros de su estado:</strong> recibe quejas sobre las aseguradoras que regula. Muchos planes de trabajo son autofinanciados (self-funded), y a esos los supervisa el Departamento de Trabajo de EE. UU. en lugar del estado. Los documentos de su plan dicen qué tipo de plan tiene.</li>
    <li><strong>Asistencia legal (legal aid) o un abogado de consumidores:</strong> vale la pena llamar si hay mucho dinero en juego.</li>
</ul>
""",
    "faqs": [
        ("¿Mi plan de salud puede negar un reclamo de emergencias porque no tenía autorización previa?", "Según las reglas de la ley No Surprises Act, la mayoría de los planes de salud privados que cubren atención de emergencia deben cubrir los servicios de emergencia sin ninguna autorización previa, aunque el hospital o el médico estén fuera de la red (45 CFR 149.110(b)(1)). Si su EOB muestra una negación por autorización previa en una visita de emergencia, pida al plan que vuelva a procesar el reclamo, y presente una apelación si se niega."),
        ("¿Por qué mi EOB muestra coseguro de fuera de la red en una visita de emergencia?", "Puede ser un error al procesar el reclamo. Para servicios de emergencia, las reglas federales dicen que su costo compartido no puede ser más alto que dentro de la red, y que lo que usted paga debe sumarse a su deducible y a su máximo de gastos de bolsillo de la red. Compare la EOB con el costo compartido de la red de su plan y pida al plan que corrija cualquier diferencia."),
        ("¿La ley No Surprises Act aplica a Medicare o a Medicaid?", "Las reglas de la No Surprises Act de esta guía aplican a los planes de salud privados, de grupo e individuales. Los planes Medicare Advantage tienen su propia regla: deben pagar la atención de emergencia haya o no haya autorización previa. Medicare Original y Medicaid tienen reglas aparte, y los detalles de Medicaid cambian según el estado."),
        ("¿A quién llamo si mi plan no corrige un reclamo de emergencia?", "Puede llamar al No Surprises Help Desk federal al 1-800-985-3059 o presentar una queja en cms.gov. También puede comunicarse con el departamento de seguros de su estado. Siga con la apelación a su plan al mismo tiempo, para que no se le pase la fecha límite."),
        ("¿Puedo pedir una revisión externa de una negación de un reclamo de emergencia?", "Sí, en la mayoría de los planes sin derechos adquiridos (non-grandfathered). Las reglas federales dicen que la revisión externa cubre las decisiones sobre si un plan está cumpliendo las protecciones contra facturas sorpresa y de costo compartido. En el proceso federal, por lo general tiene cuatro meses después de la negación final para pedirla."),
    ],
    "sources": [
        ("eCFR — 45 CFR 149.110, Preventing surprise medical bills for emergency services", "https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-B/part-149/subpart-B/section-149.110"),
        ("eCFR — 29 CFR 2590.716-4, Emergency services (job-based plans)", "https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XXV/subchapter-L/part-2590/subpart-D/section-2590.716-4"),
        ("eCFR — 45 CFR 147.136, Internal claims and appeals and external review", "https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-B/part-147/section-147.136"),
        ("Cornell LII — 29 CFR 2560.503-1, Claims procedure", "https://www.law.cornell.edu/cfr/text/29/2560.503-1"),
        ("eCFR — 42 CFR 422.113, Medicare Advantage emergency services", "https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-B/part-422/subpart-C/section-422.113"),
        ("CMS — Know your rights with insurance", "https://www.cms.gov/medical-bill-rights/know-your-rights/using-insurance"),
        ("CMS — Medical bill rights and No Surprises Help Desk", "https://www.cms.gov/medical-bill-rights"),
        ("HealthCare.gov — How to appeal an insurance company decision", "https://www.healthcare.gov/appeal-insurance-company-decision/"),
    ],
}

GUIDES = [NOT_NECESSARY, PRIOR_AUTH, SAMPLE_LETTER, ER_OUT_OF_NETWORK]
