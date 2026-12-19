"""Spanish guides on the appeal steps: internal appeal, external review, urgent appeals, Medicaid and Medicare Advantage. Machine-drafted translations: need native review.

Each guide translates one English guide (en_slug) and adds no new facts.
"""

INTERNAL_EXTERNAL = {
    "slug": "apelacion-interna-vs-revision-externa",
    "en_slug": "internal-appeal-vs-external-review",
    "topic": "appeals",
    "title": "Apelación interna vs. revisión externa: ¿cuál es la diferencia?",
    "description": "La apelación interna le pide a su plan que revise su negación. La revisión externa la manda a un revisor independiente. Compare plazos, tiempos y costos.",
    "answer": "La apelación interna le pide a su plan de salud que vuelva a revisar su propia negación. La revisión externa manda la negación a un revisor independiente fuera del plan, y el plan tiene que cumplir su decisión. En la mayoría de los planes, primero se hace la apelación interna y después, si el plan sigue diciendo que no, la revisión externa.",
    "body": """
<p class="lead">Una <strong>apelación interna (internal appeal)</strong> le pide a su plan de salud que mire otra vez su propia negación (denial). Una <strong>revisión externa (external review)</strong> manda la negación a un revisor independiente que no trabaja para el plan, y el plan tiene que seguir la decisión de ese revisor. En la mayoría de los planes de trabajo y planes individuales se hacen en orden: primero la apelación interna y, si el plan sigue diciendo que no, la revisión externa. Lo primero es buscar la fecha límite para apelar en su aviso de negación.</p>

<nav class="toc">
    <h2>En esta guía</h2>
    <ol>
        <li><a href="#basicos">Los dos pasos, en palabras sencillas</a></li>
        <li><a href="#comparacion">Comparación lado a lado</a></li>
        <li><a href="#proceso">Qué proceso de revisión externa le corresponde</a></li>
        <li><a href="#saltar">Cuándo puede ir directo a la revisión externa</a></li>
        <li><a href="#pasos">Qué hacer, paso a paso</a></li>
        <li><a href="#reunir">Qué reunir</a></li>
        <li><a href="#plazos">Plazos y de dónde vienen</a></li>
    </ol>
</nav>

<h2 id="basicos">1. Los dos pasos, en palabras sencillas</h2>

<p>Cuando un plan niega un reclamo (claim) o una solicitud de atención, las reglas federales le dan a usted un camino para disputarlo. Para los planes de trabajo, la regla básica es la regla de reclamos de la ley ERISA, <a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener" lang="en">29 CFR 2560.503-1</a>. Para la mayoría de los planes grupales e individuales que no son “grandfathered” (planes antiguos que conservan reglas anteriores a la ley ACA), la regla <a href="https://www.law.cornell.edu/cfr/text/45/147.136" target="_blank" rel="noopener" lang="en">45 CFR 147.136</a> adopta esa regla y agrega más protecciones, entre ellas la revisión externa.</p>

<ul>
    <li><strong>Apelación interna.</strong> Usted le escribe a su plan y explica por qué la negación está mal. La revisa una persona del plan que no tomó la primera decisión. Si necesita ayuda para escribirla, vea nuestra <a href="/guides/how-to-appeal-insurance-denial/" lang="en" hreflang="en">guía paso a paso para apelar</a> (en inglés).</li>
    <li><strong>Revisión externa.</strong> Si el plan mantiene su negación, usted puede pedir que decida una organización de revisión independiente (independent review organization, IRO). La IRO revisa el reclamo desde cero y no está obligada a aceptar lo que el plan concluyó antes (45 CFR 147.136(d)(2)(iii)).</li>
</ul>

<h2 id="comparacion">2. Comparación lado a lado</h2>

<table>
    <thead>
        <tr>
            <th></th>
            <th>Apelación interna</th>
            <th>Revisión externa</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td><strong>Quién decide</strong></td>
            <td>Su plan de salud</td>
            <td>Una organización de revisión independiente, fuera del plan</td>
        </tr>
        <tr>
            <td><strong>Cuándo puede presentarla</strong></td>
            <td>El plan debe darle por lo menos 180 días después de que usted recibe la negación (29 CFR 2560.503-1(h)(3)(i))</td>
            <td>Dentro de los 4 meses después de recibir la negación interna final, en el proceso federal (45 CFR 147.136(d)(2)(i)). Los procesos estatales deben dar por lo menos 4 meses (45 CFR 147.136(c)(2)(vi)).</td>
        </tr>
        <tr>
            <td><strong>Tiempo para decidir</strong></td>
            <td>30 días para atención que todavía no recibe; 60 días para atención que ya recibió; 72 horas si es urgente (29 CFR 2560.503-1(i)(2)). Esto es para planes con un solo nivel de apelación.</td>
            <td>45 días para una revisión normal; 72 horas para una revisión acelerada (expedited) (45 CFR 147.136(d)(2)(iii) y (d)(3)(iv))</td>
        </tr>
        <tr>
            <td><strong>¿Es final?</strong></td>
            <td>No. Si el plan dice que no, por lo general puede pasar a la revisión externa.</td>
            <td>El plan tiene que cumplirla. Si la IRO anula la negación, el plan debe dar la cobertura o hacer el pago de inmediato (45 CFR 147.136(d)(2)(iv)).</td>
        </tr>
        <tr>
            <td><strong>Costo para usted</strong></td>
            <td>Las reglas no ponen ninguna tarifa para presentarla. Usted puede obtener gratis copias de los documentos de su reclamo (29 CFR 2560.503-1(h)(2)(iii)).</td>
            <td>Sin costo en el proceso que maneja el Departamento de Salud y Servicios Humanos (HHS), según HealthCare.gov. Algunos procesos estatales pueden cobrar hasta $25, que se le devuelven si gana, con un máximo de $75 al año (45 CFR 147.136(c)(2)(iv)).</td>
        </tr>
        <tr>
            <td><strong>Qué cubre</strong></td>
            <td>Cualquier negación, reducción o falta de pago</td>
            <td>En el proceso federal: decisiones de criterio médico (como necesidad médica o tratamiento experimental), la cancelación retroactiva de la cobertura (rescission) y ciertos casos de facturas sorpresa. No cubre negaciones basadas solo en si usted es elegible según las reglas del plan (45 CFR 147.136(d)(1)).</td>
        </tr>
    </tbody>
</table>

<div class="key-takeaway">
    <h3>Lo más importante</h3>
    <p>La apelación interna es su oportunidad para armar el expediente: las notas de su médico, una carta de necesidad médica (<a href="/guides/letter-of-medical-necessity/" lang="en" hreflang="en">letter of medical necessity</a>, en inglés) y los criterios del propio plan. La revisión externa es el control independiente de la respuesta del plan, y el plan tiene que cumplirla.</p>
</div>

<h2 id="proceso">3. Qué proceso de revisión externa le corresponde</h2>

<ul>
    <li><strong>Planes asegurados (insured plans):</strong> planes individuales y planes de trabajo que compran la cobertura a una aseguradora. Se usa el proceso de su estado si cumple los estándares federales de protección al consumidor (45 CFR 147.136(c)). Si no los cumple, se usa un proceso federal. HealthCare.gov lo explica así: si el proceso de su estado cumple los estándares, ese es el que aplica; si no, HHS supervisa la revisión.</li>
    <li><strong>Planes de trabajo autofinanciados (self-insured):</strong> el empleador paga los reclamos con su propio dinero. Por lo general usan el proceso federal. Un proceso estatal solo aplica si obliga al plan, por ejemplo porque la ley ERISA no lo anula (45 CFR 147.136(c)(1)(ii) y (d)).</li>
    <li><strong>Planes “grandfathered”:</strong> planes antiguos que conservan ese estado bajo la Ley de Cuidado de Salud a Bajo Precio (ACA). En general están exentos de la sección 147.136. Pero las reglas de revisión externa sí se les aplican en ciertas disputas de facturas sorpresa (45 CFR 147.136(a)(1)(ii)).</li>
</ul>

<p>¿No sabe qué tipo de plan tiene? Su aviso de negación debe explicar cómo pedir la revisión externa. También puede llamar a su plan o al departamento de seguros de su estado y preguntar.</p>

<p>Medicare y Medicaid usan sistemas distintos. Para Medicare Original, vea <a href="/guides/how-to-dispute-medicare-bill/" lang="en" hreflang="en">cómo disputar una factura de Medicare</a> (en inglés). Medicaid usa apelaciones con el plan y audiencias imparciales (fair hearings) del estado, y los detalles cambian según el estado. Vea <a href="/es/guias/audiencia-imparcial-medicaid/">cómo pedir una audiencia imparcial de Medicaid</a>.</p>

<h2 id="saltar">4. Cuándo puede ir directo a la revisión externa</h2>

<p>Por lo general, primero tiene que terminar la apelación interna. Hay dos excepciones principales.</p>

<ul>
    <li><strong>Casos urgentes.</strong> Si esperar una apelación interna acelerada podría poner en grave peligro su vida, su salud o su capacidad de recuperar al máximo sus funciones, puede pedir una revisión externa acelerada al mismo tiempo que presenta una apelación interna acelerada (45 CFR 147.136(d)(3)(i)(A)). HealthCare.gov confirma que en casos urgentes puede presentar las dos a la vez. Vea también nuestra guía de <a href="/es/guias/apelacion-urgente-seguro-medico/">apelaciones urgentes</a>.</li>
    <li><strong>El plan no siguió las reglas.</strong> Si un plan no cumple estrictamente las reglas de la apelación interna, se considera que usted ya terminó el proceso interno y puede pasar a la revisión externa (45 CFR 147.136(b)(2)(ii)(F)(1)). En inglés, la regla dice que usted queda <em lang="en">“deemed to have exhausted”</em> el proceso interno, es decir, que se le trata como si ya lo hubiera agotado. Esto no aplica a fallas menores que no le hicieron daño, si el plan demuestra que tuvo una buena razón (45 CFR 147.136(b)(2)(ii)(F)(2)).</li>
</ul>

<h2 id="pasos">5. Qué hacer, paso a paso</h2>

<ol>
    <li><strong>Lea el aviso de negación.</strong> Busque la razón, la regla del plan que usaron y la fecha límite para apelar. Los códigos de su explicación de beneficios (EOB) pueden ayudar; vea nuestra <a href="/guides/eob-denial-codes-explained/" lang="en" hreflang="en">guía de códigos de negación en la EOB</a> (en inglés).</li>
    <li><strong>Pida su expediente del reclamo (claim file).</strong> Pida gratis todos los documentos que tengan que ver con su reclamo, incluidos los criterios que usó el plan.</li>
    <li><strong>Decida si es urgente.</strong> Si su médico dice que esperar podría dañar gravemente su salud, pida al mismo tiempo una apelación interna acelerada y una revisión externa acelerada.</li>
    <li><strong>Presente la apelación interna por escrito.</strong> Incluya una carta, el apoyo de su médico y cualquier registro médico. Guarde una copia y una prueba de la fecha en que la envió.</li>
    <li><strong>Lleve la cuenta del plazo del plan.</strong> Marque en su calendario 30 días, 60 días o 72 horas, según su caso.</li>
    <li><strong>Si el plan mantiene la negación, pida la revisión externa.</strong> Siga las instrucciones del aviso de negación final. Mande cualquier evidencia nueva.</li>
    <li><strong>Pida el resultado por escrito.</strong> Si el revisor anula la negación, comuníquese con el plan para asegurarse de que pague o apruebe la atención.</li>
</ol>

<div class="guide-cta-inline">
    <h3>Lo que hace BillKarma</h3>
    <p>Suba su carta de negación o su EOB, y la revisión gratuita de BillKarma lee la razón y los códigos. Le muestra qué significa la negación, sus plazos para la apelación interna y la revisión externa, y qué debe reunir. Si quiere, también puede escribir una carta de apelación que usted envía a su propio nombre. BillKarma no es un bufete de abogados y no actúa como su representante legal. Esta guía es información general, no asesoría legal.</p>
    <a href="/es/apelaciones/">Revise su negación gratis</a>
</div>

<h2 id="reunir">6. Qué reunir</h2>

<ul>
    <li>La carta de negación y la EOB</li>
    <li>Los documentos de su plan, como el resumen del plan (summary plan description) o la póliza</li>
    <li>Su expediente del reclamo, pedido al plan, con los criterios que usó</li>
    <li>Las notas de su médico, los resultados de sus pruebas y una carta de su médico que apoye la atención</li>
    <li>Su carta de apelación interna y la decisión final del plan (las necesita para la revisión externa)</li>
    <li>Un registro de llamadas, cartas y fechas</li>
</ul>

<h2 id="plazos">7. Plazos y de dónde vienen</h2>

<ul>
    <li><strong>Presentar la apelación interna:</strong> el plan debe darle por lo menos 180 días después de que usted recibe la negación (29 CFR 2560.503-1(h)(3)(i)).</li>
    <li><strong>Decisión de la apelación interna:</strong> 72 horas si es urgente (29 CFR 2560.503-1(i)(2)(i)); 30 días para atención que todavía no recibe (29 CFR 2560.503-1(i)(2)(ii)); 60 días para atención que ya recibió (29 CFR 2560.503-1(i)(2)(iii)(A)). Esto es para planes con un solo nivel de apelación.</li>
    <li><strong>Presentar la revisión externa:</strong> dentro de los 4 meses después de recibir la negación interna final, en el proceso federal (45 CFR 147.136(d)(2)(i)).</li>
    <li><strong>Decisión de la revisión externa:</strong> no más de 45 días después de que la IRO recibe la solicitud (45 CFR 147.136(d)(2)(iii)); si es acelerada, no más de 72 horas (45 CFR 147.136(d)(3)(iv)).</li>
</ul>

<p>Su aviso le da sus fechas exactas. Para saber más sobre cómo armar una apelación sólida, vea <a href="/guides/how-to-appeal-insurance-denial-and-win/" lang="en" hreflang="en">cómo apelar un reclamo de seguro negado</a> (en inglés).</p>

<div class="key-takeaway">
    <h3>Lo más importante</h3>
    <p>No se detenga después de la apelación interna. Si el plan vuelve a decir que no, la revisión externa pone la decisión en manos independientes, muchas veces sin costo para usted.</p>
</div>
""",
    "faqs": [
        ("¿Cuál es la diferencia entre una apelación interna y una revisión externa?", "Una apelación interna le pide a su propio plan de salud que vuelva a considerar su negación. Una revisión externa manda la negación a una organización de revisión independiente que no es parte de su plan. Por lo general, primero presenta la apelación interna y, si el plan sigue diciendo que no, puede pedir la revisión externa."),
        ("¿El plan tiene que cumplir la decisión de la revisión externa?", "Sí. Según las reglas federales, si el revisor independiente anula la negación, el plan debe dar la cobertura o hacer el pago de inmediato. HealthCare.gov dice que la ley obliga a su aseguradora a aceptar la decisión del revisor externo."),
        ("¿Cuánto cuesta una revisión externa?", "HealthCare.gov dice que no tiene costo en el proceso que maneja el Departamento de Salud y Servicios Humanos de EE. UU. (HHS). Algunos procesos estatales pueden cobrar una tarifa, pero las reglas federales la limitan a $25, exigen que se la devuelvan si anulan la negación y ponen un máximo de $75 al año."),
        ("¿Puedo saltarme la apelación interna e ir directo a la revisión externa?", "A veces. Si su caso es urgente, puede pedir una revisión externa acelerada al mismo tiempo que una apelación interna acelerada. Y si el plan no sigue las reglas de apelación, se le puede tratar como si ya hubiera terminado el proceso interno. La excepción son las fallas menores que no le hicieron daño."),
        ("¿Toda negación puede ir a revisión externa?", "No. En el proceso federal, la revisión externa cubre negaciones que dependen de un criterio médico, como la necesidad médica o un tratamiento experimental, la cancelación retroactiva de la cobertura y ciertas protecciones contra facturas sorpresa. Las negaciones basadas solo en si usted es elegible según las reglas del plan no pueden ir a la revisión externa federal."),
    ],
    "sources": [
        ("29 CFR 2560.503-1, Claims procedure (via Cornell LII)", "https://www.law.cornell.edu/cfr/text/29/2560.503-1"),
        ("45 CFR 147.136, Internal claims and appeals and external review processes (via Cornell LII)", "https://www.law.cornell.edu/cfr/text/45/147.136"),
        ("GovInfo, 45 CFR 147.136 (Code of Federal Regulations text)", "https://www.govinfo.gov/content/pkg/CFR-2024-title45-vol2/xml/CFR-2024-title45-vol2-sec147-136.xml"),
        ("HealthCare.gov, Internal appeals", "https://www.healthcare.gov/appeal-insurance-company-decision/internal-appeals/"),
        ("HealthCare.gov, External review", "https://www.healthcare.gov/appeal-insurance-company-decision/external-review/"),
    ],
}

URGENT = {
    "slug": "apelacion-urgente-seguro-medico",
    "en_slug": "urgent-expedited-insurance-appeal-72-hours",
    "topic": "appeals",
    "title": "Apelación urgente al seguro médico: decisión en 72 horas",
    "description": "Si esperar puede dañar gravemente su salud, puede pedir por teléfono una apelación urgente al seguro. Quién califica, la regla de 72 horas y qué decir.",
    "answer": "Si su plan le negó atención que necesita ahora y esperar semanas podría dañar gravemente su salud, puede pedir una apelación urgente (expedited appeal). En la mayoría de los planes de trabajo y planes individuales, el plan tiene 72 horas como máximo para decidir. Puede pedirla por teléfono, y lo primero es pedirle a su médico que le diga al plan que su caso es urgente.",
    "body": """
<p class="lead">Si su plan le negó atención que usted necesita ahora, y esperar semanas por una apelación normal podría dañar gravemente su salud, puede pedir una <strong>apelación urgente (expedited appeal)</strong>. En la mayoría de los planes de trabajo y planes individuales, el plan tiene <strong>72 horas como máximo</strong> para decidir. Puede empezar la solicitud por teléfono. Lo primero que debe hacer: pídale a su médico que le diga al plan, por escrito o por teléfono, que su situación es urgente.</p>

<nav class="toc">
    <h2>En esta guía</h2>
    <ol>
        <li><a href="#que-es-urgente">Qué cuenta como urgente</a></li>
        <li><a href="#pasos">Cómo pedirla, paso a paso</a></li>
        <li><a href="#guion">Qué decir por teléfono</a></li>
        <li><a href="#tratamiento-en-curso">Si su plan quiere cortar un tratamiento que ya recibe</a></li>
        <li><a href="#que-reunir">Qué reunir</a></li>
        <li><a href="#plazos">Plazos urgentes según el tipo de plan</a></li>
    </ol>
</nav>

<h2 id="que-es-urgente">Qué cuenta como urgente</h2>
<p>Aquí “urgente” no tiene nada que ver con una clínica de atención urgente (urgent care). Es un término legal para las apelaciones que no pueden esperar. Según la regla federal de reclamos para planes de trabajo, un reclamo es de atención urgente (urgent care claim) cuando usar los plazos normales (<a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener" lang="en">29 CFR 2560.503-1(m)(1)(i)</a>):</p>
<ul>
    <li>podría poner en grave peligro su vida o su salud, o su capacidad de recuperar al máximo sus funciones; o</li>
    <li>en la opinión de un médico que conoce su condición, le causaría un dolor fuerte que no se puede controlar bien sin esa atención.</li>
</ul>
<p>El plan puede decidir si es urgente usando el criterio de una “persona prudente” (prudent layperson), es decir, alguien con conocimientos de salud promedio (29 CFR 2560.503-1(m)(1)(ii)). Pero la opinión de su médico pesa mucho. Si un médico que conoce su condición decide que su reclamo es de atención urgente, el plan debe tratarlo como urgente (29 CFR 2560.503-1(m)(1)(iii)). En la mayoría de los planes que no tienen estatus de “grandfathered” (planes antiguos exentos de algunas reglas), la regla <a href="https://www.law.cornell.edu/cfr/text/45/147.136" target="_blank" rel="noopener" lang="en">45 CFR 147.136(b)(2)(ii)(B)</a> dice que el plan debe aceptar lo que decida el médico que lo atiende.</p>
<p>Las apelaciones urgentes casi siempre son por atención que usted todavía no ha recibido, como una <a href="/es/guias/autorizacion-previa-negada/">autorización previa (prior authorization) negada</a>. Una factura por atención que ya recibió por lo general no es urgente.</p>

<div class="key-takeaway">
    <strong>Lo más importante:</strong> la forma más rápida de conseguir una apelación urgente es que su médico diga que es urgente. Según la regla federal para planes de trabajo, el plan debe respetar la decisión de un médico de que el reclamo es de atención urgente.
</div>

<h2 id="pasos">Cómo pedirla, paso a paso</h2>
<ol>
    <li><strong>Llame primero al consultorio de su médico.</strong> Pida que el médico se comunique con el plan y diga que el plazo normal podría poner en grave peligro su salud. Pida también una carta corta que usted pueda enviar.</li>
    <li><strong>Llame al plan.</strong> Use el número de servicios para miembros (member services) o de apelaciones que aparece en su tarjeta o en la carta de negación (denial). Diga en inglés las palabras <em lang="en">“expedited appeal”</em> (apelación urgente) y <em lang="en">“urgent care claim”</em> (reclamo de atención urgente). En los planes de trabajo, la apelación urgente se puede pedir de palabra o por escrito (29 CFR 2560.503-1(h)(3)(vi)(A)).</li>
    <li><strong>Pida la revisión externa al mismo tiempo.</strong> En la mayoría de los planes que no son “grandfathered”, usted puede pedir una revisión externa urgente (expedited external review) cuando presenta la apelación interna urgente (internal appeal) (45 CFR 147.136(d)(3)(i)(A)). Vea la diferencia en nuestra guía sobre <a href="/es/guias/apelacion-interna-vs-revision-externa/">apelación interna y revisión externa</a>.</li>
    <li><strong>Pida un número de referencia.</strong> Anote la fecha, la hora, el nombre de la persona con quien habló y el número de referencia.</li>
    <li><strong>Envíela también por escrito.</strong> Mande por fax, por el portal o por correo electrónico su solicitud y la carta de su médico el mismo día. Las reglas permiten enviar la información por teléfono, fax u otros medios rápidos parecidos (29 CFR 2560.503-1(h)(3)(vi)(B)).</li>
    <li><strong>Cuente las horas.</strong> Si se acercan las 72 horas y no le han respondido, vuelva a llamar y pida la decisión.</li>
    <li><strong>Si el plan se niega a tratarla como urgente,</strong> pida que lo pongan por escrito y pídale a su médico que llame al director médico del plan.</li>
</ol>

<div class="key-takeaway">
    <strong>Lo que hace BillKarma:</strong> suba su carta de negación o su explicación de beneficios (EOB) y la revisión gratuita de BillKarma lee el motivo y los códigos. Le muestra qué significa la negación, su fecha límite para apelar y qué debe reunir. Si quiere, también puede escribir una carta de apelación que usted envía a su nombre. BillKarma no es un bufete de abogados y no actúa como su representante legal. <a href="/es/apelaciones/">Revise su negación gratis</a>.
</div>

<h2 id="guion">Qué decir por teléfono</h2>
<p>Este es un punto de partida general. Cámbielo según su caso. Como el personal del plan habla inglés, el guion está en inglés. Debajo le explicamos qué dice cada parte.</p>
<pre lang="en">
Hi, my name is [YOUR NAME]. My member ID is [MEMBER ID].

I am calling to request an EXPEDITED APPEAL of a denial dated
[DENIAL DATE] for [SERVICE OR DRUG], reference number [CLAIM OR
REQUEST NUMBER].

This is an urgent care claim. My doctor, [DOCTOR NAME], has
determined that waiting for a standard appeal could seriously
jeopardize my health. [He/She/They] will send a letter / has
called you.

I am also requesting an expedited external review at the same
time, if my plan allows it.

Please confirm:
1. That this request is logged as expedited.
2. The date and time you received it.
3. A reference number for this call.
4. Where I should fax or upload supporting records.

Thank you. My phone number is [PHONE NUMBER].
</pre>
<p>En español, el guion dice:</p>
<ul>
    <li>Su nombre y su número de miembro (member ID).</li>
    <li>Que llama para pedir una <strong>apelación urgente</strong> de una negación con fecha [fecha de la negación] para [servicio o medicamento], con número de referencia [número del reclamo o de la solicitud].</li>
    <li>Que es un reclamo de atención urgente, y que su médico, [nombre del médico], decidió que esperar una apelación normal podría poner en grave peligro su salud. El médico enviará una carta o ya llamó.</li>
    <li>Que también pide una revisión externa urgente al mismo tiempo, si su plan lo permite.</li>
    <li>Que le confirmen: (1) que la solicitud quedó registrada como urgente; (2) la fecha y la hora en que la recibieron; (3) un número de referencia de la llamada; y (4) a dónde debe enviar por fax o subir los documentos de apoyo.</li>
    <li>Que le den las gracias y su número de teléfono.</li>
</ul>

<h2 id="tratamiento-en-curso">Si su plan quiere cortar un tratamiento que ya recibe</h2>
<p>A veces la negación es sobre atención que usted ya está recibiendo, como una estadía en el hospital, visitas de terapia o un tratamiento con medicamentos ya aprobado.</p>
<ul>
    <li><strong>Aviso con anticipación.</strong> Si un plan de trabajo aprobó un tratamiento continuo y después lo reduce o lo termina antes de tiempo, eso es una negación que usted puede apelar. El plan debe avisarle con suficiente anticipación para que pueda apelar y recibir una decisión antes de que se corte el tratamiento (29 CFR 2560.503-1(f)(2)(ii)(A)).</li>
    <li><strong>La cobertura continúa.</strong> En la mayoría de los planes que no son “grandfathered”, la cobertura debe continuar mientras se decide la apelación bajo esas reglas (45 CFR 147.136(b)(2)(iii)).</li>
    <li><strong>Extensiones.</strong> Si pide extender un tratamiento urgente por lo menos 24 horas antes de que termine, el plan debe decidir dentro de 24 horas (29 CFR 2560.503-1(f)(2)(ii)(B)).</li>
</ul>
<p>Los planes de Medicaid administrados por compañías privadas (Medicaid managed care) tienen su propia regla: usted puede seguir recibiendo los servicios ya autorizados durante la apelación si lo pide a tiempo. Por lo general, eso es dentro de 10 días calendario después del aviso, o antes de la fecha en que el cambio entra en vigor, lo que ocurra más tarde (<a href="https://www.law.cornell.edu/cfr/text/42/438.420" target="_blank" rel="noopener" lang="en">42 CFR 438.420</a>). Los detalles cambian según el estado, así que lea su aviso con cuidado. Vea también nuestra guía sobre la <a href="/es/guias/audiencia-imparcial-medicaid/">audiencia imparcial de Medicaid</a>.</p>

<h2 id="que-reunir">Qué reunir</h2>
<ul>
    <li>La carta de negación, con cualquier número de referencia o de autorización</li>
    <li>Una carta corta de su médico que explique por qué esperar podría dañar gravemente su salud</li>
    <li>Expedientes médicos y resultados de pruebas recientes que apoyen la solicitud</li>
    <li>Su tarjeta del seguro y los números de contacto del plan, incluido el fax de apelaciones</li>
    <li>Un registro de llamadas: fecha, hora, nombre y número de referencia de cada llamada</li>
    <li>Si ayuda, una carta de necesidad médica (letter of medical necessity). Vea nuestra <a href="/es/guias/carta-de-apelacion-necesidad-medica/">carta de apelación por necesidad médica</a> o la <a href="/guides/letter-of-medical-necessity/" lang="en" hreflang="en">guía sobre la carta de necesidad médica</a> (en inglés).</li>
</ul>

<h2 id="plazos">Plazos urgentes según el tipo de plan</h2>
<table>
    <thead>
        <tr>
            <th>Tipo de plan</th>
            <th>Plazo para la decisión urgente</th>
            <th>Fuente</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Plan de trabajo, apelación interna</td>
            <td>72 horas como máximo</td>
            <td><a href="https://www.law.cornell.edu/cfr/text/29/2560.503-1" target="_blank" rel="noopener" lang="en">29 CFR 2560.503-1(i)(2)(i)</a></td>
        </tr>
        <tr>
            <td>La mayoría de los planes que no son “grandfathered”, revisión externa urgente</td>
            <td>72 horas como máximo después de que el revisor recibe la solicitud</td>
            <td><a href="https://www.law.cornell.edu/cfr/text/45/147.136" target="_blank" rel="noopener" lang="en">45 CFR 147.136(d)(3)(iv)</a></td>
        </tr>
        <tr>
            <td>Medicare Advantage, reconsideración urgente (expedited reconsideration)</td>
            <td>72 horas como máximo</td>
            <td><a href="https://www.law.cornell.edu/cfr/text/42/422.590" target="_blank" rel="noopener" lang="en">42 CFR 422.590(e)(1)</a></td>
        </tr>
        <tr>
            <td>Medicare Parte D, decisión de cobertura urgente (expedited coverage determination)</td>
            <td>24 horas como máximo</td>
            <td><a href="https://www.law.cornell.edu/cfr/text/42/423.572" target="_blank" rel="noopener" lang="en">42 CFR 423.572(a)</a></td>
        </tr>
        <tr>
            <td>Medicare Parte D, redeterminación urgente (apelación, expedited redetermination)</td>
            <td>72 horas como máximo</td>
            <td><a href="https://www.law.cornell.edu/cfr/text/42/423.590" target="_blank" rel="noopener" lang="en">42 CFR 423.590(d)(1)</a></td>
        </tr>
        <tr>
            <td>Medicaid managed care, apelación urgente</td>
            <td>72 horas como máximo (cada estado fija el plazo exacto)</td>
            <td><a href="https://www.law.cornell.edu/cfr/text/42/438.408" target="_blank" rel="noopener" lang="en">42 CFR 438.408(b)(3)</a></td>
        </tr>
    </tbody>
</table>
<p>En algunos casos estos plazos se pueden extender, así que lea su aviso. Algunos puntos más según el tipo de plan:</p>
<ul>
    <li><strong>Medicare Advantage:</strong> usted o un médico pueden pedirla de palabra o por escrito (<a href="https://www.law.cornell.edu/cfr/text/42/422.584" target="_blank" rel="noopener" lang="en">42 CFR 422.584(b)(1)</a>). Si un médico hace o apoya la solicitud y dice que el plazo normal podría poner en grave peligro su salud, el plan debe tratarla como urgente (42 CFR 422.584(c)(2)(ii)). Las apelaciones urgentes no aplican al pago de atención que usted ya recibió (42 CFR 422.584(a)). Vea nuestra guía para <a href="/es/guias/apelar-negacion-medicare-advantage/">apelar una negación de Medicare Advantage</a> o la <a href="/guides/medicare-advantage-billing-problems/" lang="en" hreflang="en">guía de problemas con Medicare Advantage</a> (en inglés).</li>
    <li><strong>Medicare Parte D:</strong> usted o quien le receta pueden pedir una redeterminación urgente de palabra o por escrito (<a href="https://www.law.cornell.edu/cfr/text/42/423.584" target="_blank" rel="noopener" lang="en">42 CFR 423.584(b)(1)</a>). Vea <a href="/guides/medicare-part-d-explained/" lang="en" hreflang="en">Medicare Parte D explicado</a> (en inglés).</li>
    <li><strong>Medicaid managed care:</strong> el plan debe tratar la apelación como urgente si el proveedor indica que el plazo normal podría poner en grave peligro su vida, su salud física o mental, o su capacidad de lograr, mantener o recuperar al máximo sus funciones (<a href="https://www.law.cornell.edu/cfr/text/42/438.410" target="_blank" rel="noopener" lang="en">42 CFR 438.410(a)</a>). Las reglas cambian según el estado.</li>
</ul>

<div class="key-takeaway">
    <strong>Lo más importante:</strong> diga <em lang="en">“expedited appeal”</em> (apelación urgente), consiga que su médico deje constancia y, si su plan lo permite, pida la revisión externa urgente al mismo tiempo. Si su caso no es urgente, vea nuestra <a href="/guides/how-to-appeal-insurance-denial/" lang="en" hreflang="en">guía de apelación normal</a> (en inglés).
</div>

<p>BillKarma no es un bufete de abogados. Esta guía es información general, no asesoría legal.</p>
""",
    "faqs": [
        ("¿Qué tan rápido deben decidir una apelación urgente al seguro?", "En los planes de trabajo, la apelación de un reclamo de atención urgente se debe decidir lo antes posible y a más tardar 72 horas después de que el plan la recibe, según 29 CFR 2560.503-1(i)(2)(i). La mayoría de los planes individuales siguen la misma regla. Los planes Medicare Advantage y los planes de Medicaid managed care también tienen un límite de 72 horas para las apelaciones urgentes."),
        ("¿Quién decide si mi apelación es urgente?", "El plan puede decidir si es urgente con el criterio de una persona prudente (prudent layperson). Pero según 29 CFR 2560.503-1(m)(1)(iii), si un médico que conoce su condición decide que su reclamo es de atención urgente, el plan debe tratarlo como urgente."),
        ("¿Puedo pedir una apelación urgente por teléfono?", "Sí. En los planes de trabajo, la apelación urgente se puede pedir de palabra o por escrito. Los planes Medicare Advantage y de la Parte D también deben aceptar solicitudes de apelación urgente de palabra. Después mándela también por escrito para tener un registro."),
        ("¿Puedo pedir la revisión externa al mismo tiempo que la apelación urgente?", "Sí, en la mayoría de los planes que no son “grandfathered”. Si esperar podría poner en grave peligro su vida, su salud o su capacidad de recuperar al máximo sus funciones, puede pedir una revisión externa urgente (expedited external review) cuando presenta la apelación interna urgente. El revisor independiente debe decidir dentro de 72 horas."),
        ("¿Qué pasa si mi plan quiere cortar un tratamiento que ya recibo?", "Si un plan de trabajo aprobó un tratamiento continuo y después lo corta antes de tiempo, debe avisarle con suficiente anticipación para que usted pueda apelar y recibir una decisión antes de que el tratamiento termine. Si pide extender un tratamiento urgente por lo menos 24 horas antes de que termine, el plan debe decidir dentro de 24 horas."),
    ],
    "sources": [
        ("29 CFR 2560.503-1 — Claims procedure (via Cornell LII)", "https://www.law.cornell.edu/cfr/text/29/2560.503-1"),
        ("45 CFR 147.136 — Internal claims and appeals and external review processes (via Cornell LII)", "https://www.law.cornell.edu/cfr/text/45/147.136"),
        ("42 CFR 422.584 — Expediting certain reconsiderations (Medicare Advantage, via Cornell LII)", "https://www.law.cornell.edu/cfr/text/42/422.584"),
        ("42 CFR 422.590 — Timeframes for reconsiderations (Medicare Advantage, via Cornell LII)", "https://www.law.cornell.edu/cfr/text/42/422.590"),
        ("42 CFR 423.572 — Timeframes for expedited coverage determinations (Part D, via Cornell LII)", "https://www.law.cornell.edu/cfr/text/42/423.572"),
        ("42 CFR 423.584 — Expediting certain redeterminations (Part D, via Cornell LII)", "https://www.law.cornell.edu/cfr/text/42/423.584"),
        ("42 CFR 423.590 — Timeframes for redeterminations (Part D, via Cornell LII)", "https://www.law.cornell.edu/cfr/text/42/423.590"),
        ("42 CFR 438.408 — Resolution of grievances and appeals (Medicaid managed care, via Cornell LII)", "https://www.law.cornell.edu/cfr/text/42/438.408"),
        ("42 CFR 438.410 — Expedited resolution of appeals (via Cornell LII)", "https://www.law.cornell.edu/cfr/text/42/438.410"),
        ("42 CFR 438.420 — Continuation of benefits (via Cornell LII)", "https://www.law.cornell.edu/cfr/text/42/438.420"),
        ("HealthCare.gov — Internal appeals", "https://www.healthcare.gov/appeal-insurance-company-decision/internal-appeals/"),
    ],
}

MEDICAID_HEARING = {
    "slug": "audiencia-imparcial-medicaid",
    "en_slug": "medicaid-denial-fair-hearing",
    "topic": "appeals",
    "title": "¿Medicaid le negó un servicio? Cómo pedir una audiencia imparcial",
    "description": "¿Medicaid o su plan de Medicaid le negó atención? Cómo funcionan las apelaciones al plan y las audiencias del estado, los plazos y cómo mantener sus servicios.",
    "answer": "Si Medicaid o su plan de Medicaid le negó, redujo o suspendió un servicio, usted tiene derecho a disputarlo. En la mayoría de los planes de atención administrada, primero apela al plan, por lo general dentro de 60 días del aviso. Si el plan vuelve a decir que no, puede pedirle al estado una audiencia imparcial ante un oficial de audiencias.",
    "body": """
<p class="lead">Si Medicaid o su plan de salud de Medicaid le negó, redujo o suspendió un servicio, usted tiene derecho a disputarlo. En la mayoría de los planes de atención administrada (managed care), primero presenta una <strong>apelación al plan (plan appeal)</strong>, por lo general dentro de <strong>60 días</strong> del aviso. Si el plan vuelve a decir que no, puede pedirle a su estado una <strong>audiencia imparcial (fair hearing)</strong> ante un oficial de audiencias (hearing officer). Cada estado maneja su propio programa de Medicaid, así que los plazos y los formularios cambian. Lo primero es buscar la fecha límite en su aviso.</p>

<nav class="toc">
    <h2>En esta guía</h2>
    <ol>
        <li><a href="#que-es">Qué es una negación de Medicaid y qué es una audiencia imparcial</a></li>
        <li><a href="#camino">Qué camino le corresponde</a></li>
        <li><a href="#pasos">Qué hacer, paso a paso</a></li>
        <li><a href="#reunir">Qué reunir</a></li>
        <li><a href="#plazos">Plazos y sus fuentes legales</a></li>
        <li><a href="#mantener">Cómo seguir recibiendo sus servicios durante la apelación</a></li>
        <li><a href="#audiencia">Qué pasa en la audiencia</a></li>
    </ol>
</nav>

<h2 id="que-es">1. Qué es una negación de Medicaid y qué es una audiencia imparcial</h2>

<p>Una negación (denial) de Medicaid es una decisión por escrito de no pagar, no aprobar o dejar de dar un servicio. Puede venir de la agencia de Medicaid de su estado o del plan de atención administrada que maneja sus beneficios (muchas veces llamado MCO, managed care organization). Las reglas federales exigen que haya una audiencia disponible cuando usted cree que la agencia actuó mal. Esto incluye la negación de servicios cubiertos, un cambio en la cantidad o el tipo de servicios, o una decisión de autorización previa (prior authorization) (<a href="https://www.ecfr.gov/current/title-42/part-431/subpart-E" target="_blank" rel="noopener" lang="en">42 CFR 431.220</a>).</p>

<p>Una <strong>audiencia imparcial</strong> es un proceso administrativo que maneja el estado. Los Centros de Servicios de Medicare y Medicaid (CMS) la describen como una forma de disputar ciertas decisiones de Medicaid tomadas por su estado. Un oficial de audiencias imparcial, que no participó en la decisión original, escucha a usted y a la agencia, y luego decide.</p>

<p>Esta guía trata de negaciones de servicios y de cobertura. Si el problema es su <em>elegibilidad</em> (le negaron Medicaid o se lo quitaron), también tiene derecho a una audiencia imparcial, por lo general directamente con la agencia del estado. Nuestra <a href="/guides/how-to-apply-for-medicaid/" lang="en" hreflang="en">guía para solicitar Medicaid</a> (en inglés) explica lo básico sobre la elegibilidad.</p>

<div class="key-takeaway">
    <h3>Lo más importante</h3>
    <p>Los detalles de Medicaid cambian según el estado. El aviso que recibió debe explicar sus derechos a una audiencia, cómo pedirla y la fecha límite (42 CFR 431.206 y 431.210). Use el aviso como su libro de reglas, y llame a la agencia de Medicaid de su estado si algo no está claro.</p>
</div>

<h2 id="camino">2. Qué camino le corresponde</h2>

<ul>
    <li><strong>Medicaid de pago por servicio (fee-for-service):</strong> el estado les paga directamente a los proveedores. Usted le pide la audiencia imparcial al estado. Algunos estados manejan las audiencias en una agencia aparte, así que presente su solicitud donde le indique el aviso.</li>
    <li><strong>Medicaid de atención administrada (managed care):</strong> su tarjeta muestra el nombre de un plan. Primero apela al plan. Los planes solo pueden tener un nivel de apelación (42 CFR 438.402(b)). Si el plan mantiene la negación, puede pedir una audiencia imparcial del estado. Algunos estados también ofrecen una revisión médica externa (external medical review) opcional; no se la pueden exigir antes de la audiencia (42 CFR 438.402(c)).</li>
</ul>

<p>Para problemas de facturación con un plan de Medicaid, como recibir una factura por atención cubierta, vea nuestras guías <a href="/guides/medicaid-managed-care-billing-disputes/" lang="en" hreflang="en">disputas de facturación con planes de Medicaid</a> (en inglés) y <a href="/guides/medicaid-billing-rights/" lang="en" hreflang="en">sus derechos de facturación con Medicaid</a> (en inglés).</p>

<h2 id="pasos">3. Qué hacer, paso a paso</h2>

<ol>
    <li><strong>Lea el aviso con cuidado.</strong> Busque quién tomó la decisión (el estado o el plan), la razón, la fecha en que el cambio empieza (effective date) y la fecha límite para apelar.</li>
    <li><strong>Si le están quitando o reduciendo un servicio que ya recibe, actúe dentro de 10 días.</strong> Pida una apelación y pida por escrito que sus servicios continúen. Puede escribir, en inglés: <em lang="en">“I am requesting that my benefits continue while my appeal is pending.”</em> Quiere decir: “Pido que mis beneficios continúen mientras mi apelación está pendiente.” Vea la sección 6.</li>
    <li><strong>Decida si es urgente.</strong> Si esperar podría poner en grave peligro su vida, su salud física o mental, o su capacidad de lograr, mantener o recuperar al máximo sus funciones, pida una apelación <strong>acelerada (expedited appeal)</strong>. Si su proveedor dice que es urgente, el plan tiene que usar el proceso rápido (<a href="https://www.ecfr.gov/current/title-42/part-438/subpart-F" target="_blank" rel="noopener" lang="en">42 CFR 438.410</a>). Vea también nuestra guía de <a href="/es/guias/apelacion-urgente-seguro-medico/">apelaciones urgentes</a>.</li>
    <li><strong>Pida su expediente y los criterios.</strong> Los planes de atención administrada deben darle gratis, si los pide, copias de los documentos relacionados con la decisión, incluidos los criterios de necesidad médica (medical necessity) (<a href="https://www.ecfr.gov/current/title-42/section-438.404" target="_blank" rel="noopener" lang="en">42 CFR 438.404(b)(2)</a>).</li>
    <li><strong>Consiga el apoyo de su proveedor.</strong> Una carta que explique por qué usted necesita el servicio, y que responda a la razón que dio el plan, suele ser el centro de su evidencia. Si la ley de su estado lo permite, un proveedor puede apelar por usted con su permiso por escrito (42 CFR 438.402(c)(1)(ii)).</li>
    <li><strong>Presente la apelación al plan</strong> (atención administrada) o <strong>la solicitud de audiencia</strong> (pago por servicio). Puede apelar de palabra o por escrito, pero después confírmelo por escrito y guarde una copia.</li>
    <li><strong>Si el plan mantiene la negación, pida una audiencia imparcial</strong> antes de la fecha límite que aparece en el aviso de decisión del plan.</li>
    <li><strong>Busque ayuda.</strong> Llame a su oficina local de asistencia legal (legal aid). Muchas ayudan gratis con audiencias de Medicaid a las personas que califican.</li>
</ol>

<div class="guide-cta-inline">
    <h3>Lo que hace BillKarma</h3>
    <p>Suba su aviso de negación de Medicaid o su explicación de beneficios (EOB), y la revisión gratuita de BillKarma lee la razón y los códigos. Le muestra qué significa la negación, su fecha límite para apelar y qué debe reunir. Si quiere, también puede escribir una carta de apelación que usted envía a su propio nombre. BillKarma no es un bufete de abogados y no es su representante legal. Esta guía es información general, no asesoría legal.</p>
    <a href="/es/apelaciones/">Revise su negación gratis</a>
</div>

<h2 id="reunir">4. Qué reunir</h2>

<ul>
    <li>El aviso de negación, con el sobre o la fecha del matasellos</li>
    <li>Su número de Medicaid y su número de miembro del plan</li>
    <li>La orden o receta de su proveedor y una carta que explique por qué lo necesita por razones médicas</li>
    <li>Registros médicos recientes, resultados de pruebas e historial de tratamiento</li>
    <li>Los criterios del plan o del estado para ese servicio (pídalos)</li>
    <li>La decisión del plan sobre su apelación, si usted está en atención administrada</li>
    <li>Nombres de testigos, como un cuidador o un terapeuta, que puedan describir lo que usted necesita</li>
    <li>Un registro de cada llamada y cada carta, con fechas</li>
</ul>

<h2 id="plazos">5. Plazos y sus fuentes legales</h2>

<p>Estos son los límites máximos federales. Su estado puede poner plazos más cortos dentro de esos límites, así que lo que diga su aviso es lo que vale.</p>

<table>
    <thead>
        <tr>
            <th>Paso</th>
            <th>Plazo federal</th>
            <th>Fuente</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Pago por servicio: pedir una audiencia imparcial</td>
            <td>Un tiempo razonable que fija el estado, no más de 90 días desde la fecha en que se envió el aviso por correo</td>
            <td>42 CFR 431.221(d)</td>
        </tr>
        <tr>
            <td>Atención administrada: apelar al plan</td>
            <td>60 días calendario desde la fecha del aviso</td>
            <td>42 CFR 438.402(c)(2)(ii)</td>
        </tr>
        <tr>
            <td>El plan decide una apelación normal</td>
            <td>No más de 30 días calendario (se puede extender hasta 14 días)</td>
            <td>42 CFR 438.408(b)(2), (c)</td>
        </tr>
        <tr>
            <td>El plan decide una apelación acelerada</td>
            <td>No más de 72 horas (se puede extender hasta 14 días)</td>
            <td>42 CFR 438.408(b)(3), (c)</td>
        </tr>
        <tr>
            <td>Atención administrada: pedir una audiencia imparcial después de la decisión del plan</td>
            <td>El estado fija un plazo de por lo menos 90 y no más de 120 días calendario desde el aviso del plan</td>
            <td>42 CFR 438.408(f)(2)</td>
        </tr>
        <tr>
            <td>El estado da una decisión final</td>
            <td>Normalmente dentro de 90 días</td>
            <td>42 CFR 431.244(f)</td>
        </tr>
    </tbody>
</table>

<p>CMS explica que algunos estados exigen pedir la audiencia dentro de 30 días del aviso, y otros dan hasta 90 días. Si el plan no cumple las reglas de avisos y plazos, se considera que usted ya terminó la apelación al plan (en inglés, <em lang="en">“deemed to have exhausted”</em>) y puede pedir una audiencia imparcial del estado de inmediato (42 CFR 438.408(c)(3)).</p>

<p>Los casos urgentes van más rápido. Cuando un plan mantiene la negación de un servicio en una apelación acelerada, o no cumple el plazo de la apelación acelerada, el estado normalmente debe decidir a más tardar 3 días hábiles después de recibir el expediente del caso que le manda el plan (42 CFR 431.244(f)(2)).</p>

<h2 id="mantener">6. Cómo seguir recibiendo sus servicios durante la apelación</h2>

<p>Si le están reduciendo, suspendiendo o quitando un servicio que ya recibe, es posible que pueda seguir recibiéndolo mientras apela:</p>

<ul>
    <li><strong>Atención administrada:</strong> el plan debe continuar sus beneficios si se cumplen todas estas condiciones: usted presenta la apelación a tiempo, el servicio lo ordenó un proveedor autorizado, la autorización original no ha vencido, y usted pide que continúen sus beneficios dentro de 10 días calendario del aviso o antes de la fecha en que empieza el cambio, lo que sea más tarde (<a href="https://www.ecfr.gov/current/title-42/section-438.420" target="_blank" rel="noopener" lang="en">42 CFR 438.420</a>).</li>
    <li><strong>Pago por servicio:</strong> si usted pide una audiencia antes de la fecha de la acción (date of action), por lo general el estado no puede quitarle los servicios hasta que se decida la audiencia (42 CFR 431.230). CMS advierte que puede haber apenas 10 días entre el aviso y la fecha de la acción.</li>
</ul>

<p>Hay un riesgo. Si la decisión final es en su contra, el estado o el plan puede, según la política de su estado, cobrarle el costo de los servicios que recibió solo por estar apelando (42 CFR 438.420(d) y 431.230(b)). Pregunte a la agencia de su estado o a la oficina de asistencia legal cómo lo maneja su estado.</p>

<div class="key-takeaway">
    <h3>Lo más importante</h3>
    <p>Si le quitan o reducen un servicio que ya recibe, el plazo de 10 días importa más que el plazo más largo para apelar. Presente la apelación y pida de inmediato que sus beneficios continúen.</p>
</div>

<h2 id="audiencia">7. Qué pasa en la audiencia</h2>

<p>Las audiencias pueden ser en persona, por teléfono o por video, según el estado. Las reglas federales le dan a usted o a su representante el derecho a:</p>

<ul>
    <li>ver su expediente y los documentos que la agencia va a usar, antes y durante la audiencia;</li>
    <li>llevar testigos;</li>
    <li>presentar sus argumentos sin interrupciones indebidas;</li>
    <li>hacer preguntas sobre las pruebas y los testigos de la otra parte, o rebatirlos (42 CFR 431.242).</li>
</ul>

<p>Puede hablar por sí mismo o usar a un abogado, un familiar, un amigo u otra persona que hable por usted (42 CFR 431.206(b)(3)). En los casos de atención administrada, el plan también es parte de la audiencia (42 CFR 438.408(f)(3)). La decisión debe ser por escrito y basarse solo en lo que consta en la audiencia (42 CFR 431.244). Si la decisión anula la negación de servicios que usted no recibió, el plan debe autorizarlos o darlos dentro de 72 horas desde el aviso (42 CFR 438.424(a)).</p>

<p>Si tiene Medicare y Medicaid a la vez, las reglas cambian según el servicio. Vea nuestra guía sobre <a href="/guides/dual-eligible-medicare-medicaid-billing/" lang="en" hreflang="en">facturación para personas con doble elegibilidad</a> (en inglés).</p>
""",
    "faqs": [
        ("¿Cuánto tiempo tengo para pedir una audiencia imparcial de Medicaid?", "Depende de su estado y de cómo recibe Medicaid. Si la agencia del estado le negó el servicio directamente, las reglas federales permiten que el estado fije un plazo de hasta 90 días desde la fecha en que se envió el aviso por correo, y algunos estados dan solo 30 días. Si está en un plan de atención administrada de Medicaid, por lo general primero apela al plan y después tiene de 90 a 120 días desde la decisión del plan, según lo que fije su estado. Su aviso le da la fecha límite exacta."),
        ("¿Tengo que apelar a mi plan de Medicaid antes de pedir una audiencia imparcial?", "Por lo general, sí. En la atención administrada, las reglas federales le permiten pedir una audiencia imparcial del estado después de que el plan mantiene su negación. Pero si el plan no cumple sus reglas de avisos o de plazos, se le trata como si ya hubiera terminado la apelación al plan, y puede ir directo a una audiencia imparcial."),
        ("¿Puedo seguir recibiendo mis servicios mientras apelo?", "Muchas veces, sí, si le están quitando, reduciendo o suspendiendo un servicio que ya recibía. Por lo general debe pedirlo dentro de 10 días del aviso o antes de que empiece el cambio, lo que sea más tarde. Si pierde, es posible que su estado le cobre el costo de los servicios que recibió durante la apelación, según la política del estado."),
        ("¿Quién me puede ayudar en una audiencia imparcial de Medicaid?", "Puede hablar por sí mismo o llevar a un abogado, un familiar, un amigo u otra persona que hable por usted. Las oficinas locales de asistencia legal (legal aid) pueden ayudarle gratis si usted califica. También tiene derecho a ver su expediente antes de la audiencia y a llevar testigos."),
        ("¿Cuánto tarda la decisión de una audiencia imparcial de Medicaid?", "Las reglas federales dicen que el estado normalmente debe tomar una decisión final dentro de 90 días. En los casos de atención administrada, ese plazo se cuenta desde que usted presentó la apelación al plan, sin contar los días que tardó en pedir la audiencia. Las audiencias aceleradas para negaciones urgentes de servicios son mucho más rápidas."),
    ],
    "sources": [
        ("CMS / Medicaid.gov, Understanding Medicaid Fair Hearings (fact sheet)", "https://www.medicaid.gov/resources-for-states/downloads/mdcid-fair-hrings-prtnr-rsurce.pdf"),
        ("eCFR, 42 CFR Part 431 Subpart E, Fair Hearings for Applicants and Beneficiaries", "https://www.ecfr.gov/current/title-42/part-431/subpart-E"),
        ("eCFR, 42 CFR Part 438 Subpart F, Grievance and Appeal System (managed care)", "https://www.ecfr.gov/current/title-42/part-438/subpart-F"),
        ("eCFR, 42 CFR 438.404, Notice of adverse benefit determination", "https://www.ecfr.gov/current/title-42/section-438.404"),
        ("eCFR, 42 CFR 438.420, Continuation of benefits pending appeal and fair hearing", "https://www.ecfr.gov/current/title-42/section-438.420"),
    ],
}

MEDICARE_ADVANTAGE = {
    "slug": "apelar-negacion-medicare-advantage",
    "en_slug": "medicare-advantage-denial-appeal",
    "topic": "appeals",
    "title": "Negación de Medicare Advantage: cómo apelar paso a paso",
    "description": "¿Su plan Medicare Advantage negó un servicio o un pago? Cómo pedir la reconsideración en 65 días, cuánto tarda el plan en decidir y qué pasa después.",
    "answer": "Pida a su plan una reconsideración (reconsideration) por escrito dentro de los 65 días desde la fecha del aviso de negación. Si esperar puede poner en grave riesgo su salud, pida una apelación rápida, que el plan debe decidir en 72 horas. Si el plan vuelve a decir que no, su caso pasa solo a un revisor independiente, sin que usted tenga que presentar nada más.",
    "body": """
<p class="lead">Una negación (denial) de Medicare Advantage es la decisión formal de su plan de no cubrir un servicio, un artículo o una factura. Esa decisión se llama “determinación de la organización” (organization determination). Usted puede apelarla. El primer paso es pedirle al plan, por escrito, una <strong>reconsideración</strong> (reconsideration). Tiene <strong>65 días</strong> desde la fecha del aviso de negación. Si el plan vuelve a decir que no, su caso pasa solo a un revisor independiente. Si esperar puede dañar su salud, pida hoy mismo una apelación rápida.</p>

<nav class="toc">
    <h2>En esta guía</h2>
    <ol>
        <li><a href="#que-significa">Qué significa una negación de Medicare Advantage</a></li>
        <li><a href="#pasos">Qué hacer, paso a paso</a></li>
        <li><a href="#reunir">Qué reunir</a></li>
        <li><a href="#plazos">Plazos y su base legal</a></li>
        <li><a href="#despues">Si el plan vuelve a decir que no: los cinco niveles</a></li>
        <li><a href="#parte-d">Las negaciones de medicamentos de la Parte D son diferentes</a></li>
        <li><a href="#alta">Alta del hospital y servicios que terminan</a></li>
    </ol>
</nav>

<h2 id="que-significa">1. Qué significa una negación de Medicare Advantage</h2>
<p>Los planes Medicare Advantage (Parte C) los manejan aseguradoras privadas que tienen contrato con Medicare. Muchos piden autorización previa (prior authorization) antes de pagar cierta atención. Cuando el plan se niega a cubrir un servicio, un artículo, un medicamento de la Parte B o un pago, las reglas federales lo llaman <strong>determinación de la organización</strong>. El plan debe enviarle un aviso por escrito que:</p>
<ul>
    <li>diga las razones específicas de la negación;</li>
    <li>le explique su derecho a pedir una reconsideración (la primera apelación);</li>
    <li>si todavía no recibió la atención, le explique el proceso de apelación normal y el proceso de apelación rápida (42 CFR 422.568(e)).</li>
</ul>
<p>Los planes también tienen plazos para tomar la primera decisión. Desde el 1 de enero de 2026, una solicitud normal (standard) de un servicio o artículo debe decidirse en un máximo de <strong>7 días calendario</strong> (42 CFR 422.568(b)(1)(ii)). Una solicitud rápida (expedited) debe decidirse en un máximo de <strong>72 horas</strong> (42 CFR 422.572(a)). Si el plan no le avisa a tiempo, ese retraso cuenta como una negación que usted puede apelar (42 CFR 422.568(f)).</p>
<p>Las razones más comunes de negación son: “no es médicamente necesario” (not medically necessary), falta de autorización previa, un proveedor fuera de la red (out-of-network) o falta de registros médicos. Si su aviso o su explicación de beneficios (EOB, Explanation of Benefits) muestra un código como <a href="/denial-codes/co-50/" lang="en" hreflang="en">CO-50</a> (en inglés), que significa “no es médicamente necesario”, o <a href="/denial-codes/co-197/" lang="en" hreflang="en">CO-197</a> (en inglés), que significa “falta la autorización”, esas páginas explican el código. Si la negación es por necesidad médica (medical necessity), vea también nuestra guía sobre la <a href="/es/guias/negacion-no-medicamente-necesario/">negación por “no es médicamente necesario”</a>. Para errores de facturación y problemas de red en estos planes, vea nuestra <a href="/guides/medicare-advantage-billing-problems/" lang="en" hreflang="en">guía de problemas de facturación de Medicare Advantage</a> (en inglés).</p>
<div class="key-takeaway"><strong>Lo más importante:</strong> una negación es una decisión que usted puede cuestionar. No es la última palabra. El plan debe explicarle sus razones por escrito, y la primera apelación tiene plazos fijos que ponen las reglas federales.</div>

<h2 id="pasos">2. Qué hacer, paso a paso</h2>
<ol>
    <li><strong>Busque la fecha del aviso.</strong> Sus 65 días se cuentan desde esa fecha. Anote la fecha límite en su calendario.</li>
    <li><strong>Decida si es urgente.</strong> Si todavía no recibió la atención y esperar los 30 días normales podría poner en grave riesgo su vida, su salud o su capacidad de recuperar al máximo sus funciones, pida una <strong>reconsideración rápida</strong> (fast reconsideration). Si un médico dice que es urgente, el plan tiene que hacerla rápida (42 CFR 422.584(c)(2)). En inglés puede decir: <em lang="en">“I am requesting an expedited reconsideration. Waiting could seriously jeopardize my health.”</em> Quiere decir: “Pido una reconsideración rápida. Esperar podría poner en grave riesgo mi salud.” Las apelaciones rápidas no sirven para facturas de atención que ya recibió.</li>
    <li><strong>Pida al plan el expediente completo.</strong> Pida los criterios clínicos o la regla de cobertura que usó el plan, y copias de su expediente del caso (case file). Por ejemplo: <em lang="en">“Please send me the clinical criteria you used and a copy of my case file.”</em> Quiere decir: “Por favor, envíenme los criterios clínicos que usaron y una copia de mi expediente.” Su aviso explica cómo comunicarse con el plan.</li>
    <li><strong>Hable con su médico.</strong> Pídale una carta que responda a la razón exacta que dio el plan. Nuestra guía sobre <a href="/guides/ask-doctor-for-letter-of-medical-necessity/" lang="en" hreflang="en">cómo pedirle a su médico una carta de necesidad médica</a> (en inglés) explica qué pedir.</li>
    <li><strong>Presente la reconsideración por escrito.</strong> Envíela a la dirección, al fax o al portal que aparece en el aviso. Incluya su nombre, su número de miembro (member ID), el servicio o reclamo (claim), las razones por las que no está de acuerdo y sus pruebas. Un plan puede aceptar solicitudes por teléfono, pero por escrito usted se queda con un registro.</li>
    <li><strong>Guarde pruebas.</strong> Guarde una copia de todo lo que envíe, junto con las confirmaciones de fax, los recibos de correo certificado o capturas de pantalla del portal. Anote la fecha y el nombre de cada persona con quien hable.</li>
    <li><strong>Vigile el plazo del plan.</strong> Si el plan no decide a tiempo, eso cuenta como si mantuviera la negación, y el plan tiene que enviar su expediente a la Entidad de Revisión Independiente (Independent Review Entity) (42 CFR 422.590(d)).</li>
</ol>

<div class="guide-cta-inline">
    <h3>Lo que hace BillKarma</h3>
    <p>Suba su aviso de negación de Medicare Advantage o su EOB. La revisión gratuita de BillKarma lee la razón y los códigos, y le muestra qué significa la negación, su fecha límite para apelar y qué debe reunir. Si usted quiere, también puede escribir una carta de apelación que usted envía a su propio nombre. BillKarma no es un bufete de abogados y no es su representante legal. Esta guía es información general, no asesoría legal.</p>
    <a href="/es/apelaciones/">Revisar mi negación gratis</a>
</div>

<h2 id="reunir">3. Qué reunir</h2>
<ul>
    <li>El aviso de negación (la determinación de la organización) y cualquier EOB del reclamo</li>
    <li>Su tarjeta de miembro y la dirección, el fax o el portal de apelaciones del plan</li>
    <li>Los criterios o la política de cobertura del plan para ese servicio, si los puede conseguir</li>
    <li>La carta de su médico que explique por qué necesita la atención, y las notas de consulta, resultados de pruebas e informes de imágenes que tengan que ver</li>
    <li>Una lista de los tratamientos que ya probó y cómo le fue con ellos</li>
    <li>Cualquier solicitud de autorización previa y la respuesta del plan</li>
    <li>Si negaron un pago: la factura detallada (itemized bill) y el comprobante de pago, si ya pagó</li>
    <li>Un registro de llamadas: fecha, hora, con quién habló y qué le dijeron</li>
</ul>

<h2 id="plazos">4. Plazos y su base legal</h2>
<table>
    <thead>
        <tr>
            <th>Paso</th>
            <th>Plazo</th>
            <th>Fuente</th>
        </tr>
    </thead>
    <tbody>
        <tr>
            <td>Usted pide la reconsideración al plan</td>
            <td>65 días desde la fecha del aviso</td>
            <td>42 CFR 422.582(b); Medicare.gov</td>
        </tr>
        <tr>
            <td>El plan decide: atención que todavía no recibió</td>
            <td>30 días calendario</td>
            <td>42 CFR 422.590(a)</td>
        </tr>
        <tr>
            <td>El plan decide: solicitud de pago</td>
            <td>60 días calendario</td>
            <td>42 CFR 422.590(b)</td>
        </tr>
        <tr>
            <td>El plan decide: medicamento de la Parte B</td>
            <td>7 días calendario</td>
            <td>42 CFR 422.590(c)</td>
        </tr>
        <tr>
            <td>El plan decide: apelación rápida</td>
            <td>72 horas</td>
            <td>42 CFR 422.590(e)</td>
        </tr>
        <tr>
            <td>Extensiones (servicios, no medicamentos de la Parte B)</td>
            <td>Hasta 14 días calendario más, con aviso por escrito</td>
            <td>42 CFR 422.590(f)</td>
        </tr>
    </tbody>
</table>
<p>Si se le pasaron los 65 días, todavía puede presentar la apelación. La solicitud debe ser por escrito y explicar por qué llega tarde. El plan puede extender el plazo si hay una buena razón (good cause) (42 CFR 422.582(c)).</p>
<p>También importa quién decide. La reconsideración la debe hacer alguien que no participó en la primera decisión. Si la negación fue por necesidad médica, la decisión la debe tomar un médico con la experiencia adecuada para ese servicio (42 CFR 422.590(h)).</p>

<h2 id="despues">5. Si el plan vuelve a decir que no: los cinco niveles</h2>
<p>Medicare.gov describe cinco niveles de apelación para Medicare Advantage:</p>
<ol>
    <li><strong>Reconsideración del plan.</strong> Es el paso que explicamos arriba.</li>
    <li><strong>Entidad de Revisión Independiente (Independent Review Entity, IRE).</strong> Si el plan mantiene la negación, toda o en parte, tiene que enviar su caso a este revisor externo que tiene contrato con Medicare (42 CFR 422.592). Usted no tiene que presentar nada: el envío es automático.</li>
    <li><strong>Audiencia ante un juez de derecho administrativo (Administrative Law Judge, ALJ)</strong> en la Oficina de Audiencias y Apelaciones de Medicare (Office of Medicare Hearings and Appeals). Debe pedirla dentro de los 60 días después de la decisión de la IRE. La cantidad en disputa debe llegar a un mínimo que cambia cada año: <strong>$200</strong> para solicitudes presentadas en 2026, y Medicare.gov indica $200 también para 2027.</li>
    <li><strong>Consejo de Apelaciones de Medicare (Medicare Appeals Council).</strong> Debe pedirlo dentro de los 60 días después de la decisión del juez.</li>
    <li><strong>Tribunal federal de distrito (federal district court).</strong> Debe presentar el caso dentro de los 60 días después de la decisión del Consejo. El mínimo es <strong>$1,960</strong> para 2026 y $2,000 para 2027. Es posible que pueda sumar varios reclamos para llegar a ese mínimo.</li>
</ol>
<div class="key-takeaway"><strong>Lo más importante:</strong> usted solo tiene que empezar el proceso una vez. Después de pedir la reconsideración, si el plan dice que no, el caso pasa a revisión independiente sin que usted presente otra solicitud. Lea cada aviso nuevo para saber la siguiente fecha límite.</div>

<h2 id="parte-d">6. Las negaciones de medicamentos de la Parte D son diferentes</h2>
<p>Si su plan le negó un medicamento recetado de la Parte D (el beneficio de medicamentos de farmacia, no un medicamento de la Parte B que le ponen en una clínica), los pasos tienen otros nombres y otros plazos:</p>
<ul>
    <li><strong>Determinación de cobertura (coverage determination).</strong> Es la primera decisión del plan. Solicitudes normales: 72 horas. Solicitudes rápidas: 24 horas (42 CFR 423.568, 423.572). Si usted pide una excepción (exception request), el plazo empieza cuando el plan recibe la declaración de apoyo de quien le recetó el medicamento.</li>
    <li><strong>Redeterminación (redetermination).</strong> Es su primera apelación. Tiene 65 días desde la fecha del aviso (42 CFR 423.582). El plan decide en 7 días, en 14 días si es una solicitud de pago, o en 72 horas si es rápida (42 CFR 423.590).</li>
    <li><strong>Entidad de Revisión Independiente.</strong> A diferencia de la Parte C, este paso no es automático cuando el plan dice que no. Usted o quien le recetó el medicamento deben pedirlo por escrito dentro de los 60 días después de la redeterminación (42 CFR 423.600). Si el plan no cumple su propio plazo, tiene que enviar su solicitud a la IRE.</li>
</ul>
<p>Para entender cómo funcionan las listas de medicamentos (formularies) y los niveles (tiers) de la Parte D, vea <a href="/guides/medicare-part-d-explained/" lang="en" hreflang="en">Medicare Part D explained</a> (en inglés).</p>

<h2 id="alta">7. Alta del hospital y servicios que terminan</h2>
<p>Hay un proceso diferente y más rápido cuando el hospital planea darle de alta, o cuando termina su atención de enfermería especializada (skilled nursing), atención médica en el hogar (home health), cuidados paliativos (hospice) o rehabilitación ambulatoria (CORF). Estas apelaciones no van a su plan. Van a una Organización para el Mejoramiento de la Calidad centrada en el beneficiario y la familia (BFCC-QIO). Medicare.gov dice que, si está en el hospital, debe pedirla a más tardar en la fecha de alta planeada. En los otros casos, debe pedirla a más tardar al mediodía del día antes de que terminen los servicios. Vea nuestra guía sobre <a href="/guides/medicare-skilled-nursing-home-health-ending-appeal/" lang="en" hreflang="en">cómo apelar cuando termina la enfermería especializada o la atención en el hogar</a> (en inglés). Si el hospital le cambió a estado de observación (observation status), lea <a href="/guides/hospital-changed-inpatient-to-observation-appeal/" lang="en" hreflang="en">cómo apelar un cambio a observación</a> (en inglés).</p>
<p>Medicare Original tiene su propio proceso, que incluye el programa piloto de autorización previa WISeR. Nuestra <a href="/guides/medicare-wiser-prior-authorization/" lang="en" hreflang="en">guía de WISeR</a> (en inglés) lo explica. Si su plan es de Humana, vea nuestra <a href="/guides/humana-billing-disputes-guide/" lang="en" hreflang="en">guía de disputas de facturación con Humana</a> (en inglés). Para recibir ayuda gratuita y personal, el Programa Estatal de Asistencia sobre Seguros de Salud (SHIP) de su estado asesora a las personas con Medicare.</p>
""",
    "faqs": [
        ("¿Cuánto tiempo tengo para apelar una negación de Medicare Advantage?", "Debe pedirle a su plan una reconsideración dentro de los 65 días desde la fecha del aviso de negación del plan. Así lo dicen Medicare.gov y la regla federal (42 CFR 422.582). Si se le pasa la fecha límite, puede pedir más tiempo por escrito y explicar por qué llega tarde."),
        ("¿Qué tan rápido tiene que decidir mi apelación un plan Medicare Advantage?", "Si todavía no recibió la atención, el plan tiene hasta 30 días calendario. Si es una solicitud de pago, tiene hasta 60 días calendario. Si es un medicamento de la Parte B, 7 días calendario. Una apelación rápida (expedited) se debe decidir en 72 horas. El plan puede extender algunos de estos plazos hasta 14 días más, y tiene que avisarle por escrito."),
        ("¿Qué pasa si mi plan vuelve a decir que no?", "Si el plan mantiene la negación, toda o en parte, tiene que enviar su caso a una Entidad de Revisión Independiente (Independent Review Entity) que tiene contrato con Medicare. Usted no tiene que presentar nada para este paso. Si el plan no decide a tiempo, eso también cuenta como una negación y el caso pasa a la Entidad de Revisión Independiente."),
        ("¿Las negaciones de medicamentos de la Parte D se apelan igual?", "No. Las negaciones de medicamentos de la Parte D tienen su propio proceso. Usted le pide al plan una redeterminación (redetermination) dentro de los 65 días desde la fecha del aviso. El plan decide en 7 días (14 días si es una solicitud de pago, o 72 horas si es rápida). Si dice que no, usted mismo tiene que pedir la revisión a la Entidad de Revisión Independiente, dentro de los 60 días."),
        ("¿Mi médico puede apelar por mí?", "Sí. El médico que lo atiende puede pedir una reconsideración normal en su nombre después de avisarle a usted, y cualquier médico puede pedir o apoyar una apelación rápida. Si su médico dice que esperar podría poner en grave riesgo su vida, su salud o su capacidad de recuperar al máximo sus funciones, el plan tiene que hacer la apelación rápida."),
    ],
    "sources": [
        ("Medicare.gov — Appeals in Medicare health plans", "https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/medicare-health-plans"),
        ("Medicare.gov — Appeals in a Medicare drug plan", "https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/drug-plans"),
        ("Medicare.gov — Fast appeals", "https://www.medicare.gov/providers-services/claims-appeals-complaints/appeals/fast-appeals"),
        ("eCFR — 42 CFR Part 422 Subpart M (422.568, 422.572, 422.582, 422.584, 422.590, 422.592)", "https://www.ecfr.gov/current/title-42/part-422/subpart-M"),
        ("eCFR — 42 CFR Part 423 Subpart M (Part D: 423.568 to 423.600)", "https://www.ecfr.gov/current/title-42/part-423/subpart-M"),
        ("CMS — Interoperability and Prior Authorization Final Rule (CMS-0057-F) fact sheet", "https://www.cms.gov/newsroom/fact-sheets/cms-interoperability-and-prior-authorization-final-rule-cms-0057-f"),
        ("Federal Register — Medicare Appeals: Adjustment to the Amount in Controversy Threshold Amounts for Calendar Year 2026", "https://www.govinfo.gov/content/pkg/FR-2025-12-04/html/2025-21879.htm"),
    ],
}

GUIDES = [INTERNAL_EXTERNAL, URGENT, MEDICAID_HEARING, MEDICARE_ADVANTAGE]
