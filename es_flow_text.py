"""Spanish for the bill-check pages: {template: {English as it stands in the template: Spanish}}.

es_flow swaps these in when it loads a template for a Spanish page, so each page keeps one template and one script. The
English must match the template letter for letter: tests/test_es_flow.py fails when a page's English changes and its
Spanish doesn't. Machine-drafted Spanish: needs native review.
"""

SPANISH_LAYOUT = {'{% extends "base.html" %}': '{% extends "es_base.html" %}'}

SCAN_FAQS = """{% set faqs = [
    {"q": "¿Revisar la factura es gratis de verdad?", "a": "Sí. Subir su factura y ver cuántos cargos parecen incorrectos, y cuánto dinero suman, es gratis y no necesita cuenta. Si marcamos cargos, puede desbloquear el informe completo, con cada cargo marcado, una carta de disputa y un guion para llamar, por $" ~ report_price ~ "."},
    {"q": "¿Qué revisan?", "a": "Comparamos cada línea con lo que paga Medicare por el mismo código. También buscamos el mismo cargo cobrado dos veces, pruebas que debieron cobrarse juntas y niveles de visita que parecen más altos que la atención recibida."},
    {"q": "¿Qué necesito?", "a": "Una factura detallada (itemized bill), en foto o PDF, y el código postal (ZIP code) del lugar donde recibió atención. Una factura resumida no tiene códigos que revisar, así que primero pida al hospital la detallada."},
    {"q": "Si marcan un cargo, ¿quiere decir que el hospital se equivocó?", "a": "No. Quiere decir que vale la pena preguntar por él. La tarifa de Medicare es un punto de comparación, no el precio que el hospital tiene que cobrarle, y el resultado depende del hospital."},
    {"q": "¿Qué partes están en inglés?", "a": "La carta de disputa y el guion para llamar están en inglés, porque los lee la oficina de facturación del hospital. En el informe le explicamos en español qué dice cada uno. El correo electrónico con su enlace también llega en inglés."},
] %}"""

SCAN = SPANISH_LAYOUT | {
    """{% set faqs = [
    {"q": "Is the bill check really free?", "a": "Yes. Uploading your bill and seeing how many charges look wrong, and how much money they add up to, is free with no account. If we flag charges, you can unlock the full report, with every flagged charge, a dispute letter and a phone script, for $" ~ report_price ~ "."},
    {"q": "What do you check for?", "a": "Each line against what Medicare pays for the same code, the same charge billed twice, tests that should have been billed together, and visit levels that look higher than the care."},
    {"q": "What do I need?", "a": "An itemized bill, as a photo or PDF, and the zip code where you had the care. A summary bill has no codes to check, so ask the hospital for the itemized one first."},
] %}""": SCAN_FAQS,
    "{% block title %}Scan Your Bill - BillKarma{% endblock %}": "{% block title %}{{ og_title }}{% endblock %}",
    "Upload your medical bill for a free AI-powered audit. Every charge is checked against Medicare rates to flag errors, duplicates, and overcharges in seconds.":
        "{{ og_description }}",
    '"name": "BillKarma Medical Bill Scanner"': '"name": "BillKarma: revisión de facturas médicas",\n  "inLanguage": "es"',
    '"url": "https://billkarma.app/scan"': '"url": "https://billkarma.app/es/escanear/"',
    '"description": "Free medical bill audit"': '"description": "Revisión gratuita de su factura médica"',
    "Upload your medical bill for a free AI-powered audit. Every charge is compared against CMS Medicare rates to flag errors, duplicates, and overcharges instantly.":
        "Suba su factura médica para una revisión gratuita. Comparamos cada cargo con las tarifas de Medicare y marcamos duplicados y otros cargos que vale la pena preguntar.",
    '["Medicare rate comparison", "Duplicate charge detection", "Unbundling detection", "Upcoding detection", "Potential savings calculation"]':
        '["Comparación con las tarifas de Medicare", "Cargos duplicados", "Cargos separados que deberían ir juntos", "Niveles de visita altos"]',
    "<h1>Check your hospital bill</h1>": "<h1>Revise su factura de hospital</h1>",
    "Add a photo or PDF of your itemized bill. We check every charge and show you how much may be wrong.":
        "Agregue una foto o un PDF de su factura detallada (itemized bill). Revisamos cada cargo y le mostramos cuánto podría estar mal.",
    ">Upload your bill</h2>": ">Suba su factura</h2>",
    "Photo, screenshot, or PDF. We extract every charge automatically.": "Foto, captura de pantalla o PDF. Leemos cada cargo automáticamente.",
    'aria-label="Select bill files to upload"': 'aria-label="Elija los archivos de su factura"',
    "Choose files or take a photo": "Elija archivos o tome una foto",
    "JPG, PNG, HEIC, or PDF. Multiple pages OK.": "JPG, PNG, HEIC o PDF. Puede subir varias páginas.",
    "+ Add more pages": "+ Agregar más páginas",
    '<a href="/paste-bill">No photo? Paste the charges instead</a>': '<a href="/es/pegar-factura/">¿No tiene foto? Pegue los cargos</a>',
    "Have insurance? Add your statement too (optional)": "¿Tiene seguro? Agregue también su estado de cuenta (opcional)",
    "The &ldquo;Explanation of Benefits&rdquo; from your insurer shows what you should owe. We compare it with the bill.":
        "La explicación de beneficios (Explanation of Benefits, EOB) de su seguro muestra lo que usted debería pagar. La comparamos con la factura.",
    """Insurance portal screenshots <span class="text-gray-400 font-normal text-xs">(optional)</span>""":
        """Capturas de pantalla del portal de su seguro <span class="text-gray-400 font-normal text-xs">(opcional)</span>""",
    "Screenshots from your insurance company's online portal — e.g. claim status pages, payment history, or messages from your insurer. These aren't OCR'd but are attached to your dispute as supporting evidence.":
        "Capturas del portal de su seguro en internet: estado de reclamos, pagos o mensajes. No las leemos automáticamente; se adjuntan a su disputa como respaldo.",
    "Portal screenshots showing balances or claim details strengthen your dispute.": "Las capturas que muestran saldos o detalles del reclamo respaldan su disputa.",
    ">Evidence:</span>": ">Documentos:</span>",
    ">Bill</span>": ">Factura</span>",
    ">Portal</span>": ">Capturas</span>",
    """Zip code <span class="text-red-400">*</span>""": """Código postal (ZIP code) <span class="text-red-400">*</span>""",
    "Use the zip code where the medical service was provided, not your home zip. Medicare reimbursement rates vary by location, and this is the benchmark we compare against.":
        "Use el código postal del lugar donde recibió atención, no el de su casa. Las tarifas de Medicare cambian según el lugar, y con ellas comparamos su factura.",
    """Email <span class="text-gray-400 font-normal text-xs">(optional)</span>""": """Correo electrónico <span class="text-gray-400 font-normal text-xs">(opcional)</span>""",
    "We'll email you a copy of your analysis report. We don't send marketing emails or share your address. If you start an autopilot dispute later, we'll also send you case updates here.":
        "Le enviaremos una copia de su informe, en inglés. No enviamos publicidad ni compartimos su correo. Si más adelante inicia una disputa con nosotros, también le avisaremos aquí.",
    'placeholder="you@example.com"': 'placeholder="usted@example.com"',
    ">Analyze my bill</span>": ">Revisar mi factura</span>",
    "Free to check, no account. ${{ report_price }} only if you want the full report.":
        "Revisar es gratis y sin cuenta. ${{ report_price }} solo si quiere el informe completo.",
    '<span id="error-text">Something went wrong.</span>': '<span id="error-text">Algo falló.</span>',
    "The full report shows every flagged charge, with a dispute letter and a phone script":
        "El informe completo muestra cada cargo marcado, con una carta de disputa y un guion para llamar (los dos en inglés, explicados en español)",
    "Nothing is sent to the hospital. You decide what to do with the report": "No le enviamos nada al hospital. Usted decide qué hacer con el informe",
    "What happens to your upload": "Qué pasa con lo que usted sube",
    "An AI service (Google Gemini) reads your photo or PDF. We do not save the file itself.":
        "Un servicio de inteligencia artificial (Google Gemini) lee su foto o PDF. No guardamos el archivo.",
    "We keep what was read from it: the hospital name, each charge with its code and amount, and the last four digits of the account number. We do not save the patient name from the bill.":
        "Guardamos lo que se leyó: el nombre del hospital, cada cargo con su código y su cantidad, y los últimos cuatro dígitos del número de cuenta. No guardamos el nombre del paciente que aparece en la factura.",
    "If you give an email address, we save it to send you the report.": "Si nos da un correo electrónico, lo guardamos para enviarle el informe.",
    "We do not yet delete saved bills on a schedule. To have yours deleted, email support@billkarma.app.":
        "Todavía no borramos las facturas guardadas en una fecha fija. Para que borremos la suya, escriba a support@billkarma.app.",
    ">Analyzing your bill</p>": ">Estamos revisando su factura</p>",
    ">Building your report</h2>": ">Preparando su informe</h2>",
    "This usually takes under a minute. We compare your bill against Medicare rates, coding rules, and your uploaded evidence.":
        "Normalmente tarda menos de un minuto. Comparamos su factura con las tarifas de Medicare, las reglas de códigos y los documentos que subió.",
    ">Preparing upload...</p>": ">Preparando los archivos...</p>",
    ">Estimated time remaining: under 1 minute</p>": ">Tiempo aproximado: menos de 1 minuto</p>",
    "Live processing": "En proceso",
    "Uploading files...": "Subiendo los archivos...",
    "Extracting line items...": "Leyendo cada cargo...",
    "Matching EOB to bill...": "Comparando el estado de cuenta del seguro con la factura...",
    "Detecting billing errors...": "Buscando errores de facturación...",
    "Checking prices...": "Revisando los precios...",
    "What we're checking": "Qué estamos revisando",
    "Overcharges vs Medicare benchmarks": "Cargos altos comparados con Medicare",
    "Duplicate or unbundled line items": "Cargos duplicados o cobrados por separado",
    "Insurance/EOB mismatches": "Diferencias con el estado de cuenta de su seguro (EOB)",
    "Charges worth questioning": "Cargos que vale la pena preguntar",
    ">What we check</h2>": ">Qué revisamos</h2>",
    "Prices against Medicare": "Precios comparados con Medicare",
    "Each billing code next to what Medicare pays for it.": "Cada código de facturación junto a lo que paga Medicare por él.",
    "Duplicate charges</div>": "Cargos duplicados</div>",
    "The same service billed twice or more.": "El mismo servicio cobrado dos veces o más.",
    "Overlapping tests": "Pruebas que se traslapan",
    "Services that should be billed together.": "Servicios que deberían cobrarse juntos.",
    "Visit levels": "Niveles de visita",
    "Codes billed at a higher level than the visit suggests.": "Códigos cobrados en un nivel más alto de lo que sugiere la visita.",
    'Only have a summary bill? <a href="/itemized-bill">Request the itemized version</a>.':
        '¿Solo tiene una factura resumida? <a href="/es/guias/como-obtener-factura-detallada-hospital/">Vea cómo pedir la detallada</a>.',
    '<h2 class="bk-h2">Questions</h2>': '<h2 class="bk-h2">Preguntas</h2>',
    # Script
    "'Bill, insurance statement and screenshots added'": "'Agregó la factura, el estado de cuenta del seguro y las capturas'",
    "'Good: we can check your bill against your insurance statement'": "'Bien: podemos comparar su factura con el estado de cuenta de su seguro'",
    "'Page ' + (i + 1)": "'Página ' + (i + 1)",
    "'Image may be blurry/low contrast.'": "'La imagen puede estar borrosa.'",
    "'Image looks too dark.'": "'La imagen se ve muy oscura.'",
    "'Image may be overexposed/glare-heavy.'": "'La imagen puede tener demasiada luz o reflejos.'",
    "'Low resolution can reduce OCR accuracy.'": "'La imagen es pequeña y puede que no leamos bien algunos datos.'",
    "'Capture quality warning: '": "'Revise la foto: '",
    "'Capture quality looks good.'": "'La foto se ve bien.'",
    "return 'a few seconds';": "return 'unos segundos';",
    "' seconds'": "' segundos'",
    "(mins === 1 ? ' minute' : ' minutes')": "(mins === 1 ? ' minuto' : ' minutos')",
    "'Estimated time remaining: ' +": "'Tiempo aproximado: ' +",
    "'Estimated time remaining: finishing now...'": "'Terminando...'",
    "'Estimated time remaining: under 1 minute'": "'Tiempo aproximado: menos de 1 minuto'",
    "'Processing...'": "'Revisando...'",
    "'Preparing upload...'": "'Preparando los archivos...'",
    "fetch('/api/scan'": "fetch('/api/scan?lang=es'",
    "'Upload failed. Please try again.'": "'No se pudieron subir los archivos. Intente de nuevo.'",
    "'Analysis complete. Opening your report...'": "'Listo. Abriendo su informe...'",
    "(data.data.needs_review ? '/confirm/' : '/results/') + billId": "(data.data.needs_review ? '/confirm/' : '/results/') + billId + '?lang=es'",
    "'No bill ID returned.'": "'Algo falló. Intente de nuevo.'",
    "submitText.textContent = 'Analyze my bill'": "submitText.textContent = 'Revisar mi factura'",
    "err.message || 'Something went wrong.'": "err instanceof TypeError ? 'No pudimos conectarnos con BillKarma. Revise su conexión e intente de nuevo.' : err.message || 'Algo falló.'",
}

PASTE = SPANISH_LAYOUT | {
    "<h1>Paste your hospital bill</h1>": "<h1>Pegue los cargos de su factura</h1>",
    "Copy the charges from your hospital&rsquo;s website or a PDF. We&rsquo;ll show you which ones are worth asking about.":
        "Copie los cargos del sitio web del hospital o de un PDF, tal como aparecen en inglés. Le mostraremos por cuáles vale la pena preguntar.",
    'for="paste-text">Your charges</label>': 'for="paste-text">Sus cargos</label>',
    "Include the date, the 5-digit code and the amount for each charge. Leave out your name and account number.":
        "Incluya la fecha, el código de 5 dígitos y la cantidad de cada cargo. Escriba las fechas como en la factura: mes/día/año. No incluya su nombre ni su número de cuenta.",
    "ZIP code of care</label>": "Código postal (ZIP code) del hospital</label>",
    '<span class="bk-muted">(optional)</span>': '<span class="bk-muted">(opcional)</span>',
    'style="margin-top: 24px">Check my charges</button>': 'style="margin-top: 24px">Revisar mis cargos</button>',
    "Free to check, no account. ${{ report_price }} only if you want the full report.":
        "Revisar es gratis y sin cuenta. ${{ report_price }} solo si quiere el informe completo.",
    "No codes on your bill?": "¿Su factura no tiene códigos?",
    'That&rsquo;s a summary bill, and it can&rsquo;t be checked line by line. <a href="/itemized-bill">Ask the hospital for the itemized one</a>, or <a href="/scan">upload a photo or PDF</a> instead.':
        'Es una factura resumida y no se puede revisar línea por línea. <a href="/es/guias/como-obtener-factura-detallada-hospital/">Pida al hospital la factura detallada (itemized bill)</a> o <a href="/es/escanear/">suba una foto o un PDF</a>.',
    'No AI reads what you paste. We save the charges so you can come back to your results, but not the text itself. <a href="/privacy/">Privacy</a>':
        'Ninguna inteligencia artificial lee lo que usted pega. Guardamos los cargos para que pueda volver a sus resultados, pero no el texto. <a href="/privacy/" lang="en" hreflang="en">Privacy</a> (en inglés)',
    "button.textContent = 'Check my charges';": "button.textContent = 'Revisar mis cargos';",
    "'Paste at least one charge first.'": "'Primero pegue al menos un cargo.'",
    "'Enter the 5-digit ZIP code where you had the care.'": "'Escriba el código postal (ZIP code) de 5 dígitos del lugar donde recibió atención.'",
    r"'Checking\u2026'": "'Revisando…'",
    "fetch('/api/paste-bill'": "fetch('/api/paste-bill?lang=es'",
    "'Something went wrong. Please try again in a minute.'": "'Algo falló. Intente de nuevo en un minuto.'",
    "window.location.href = body.data.next;": "window.location.href = body.data.next + '?lang=es';",
    r"'We couldn\u2019t reach BillKarma. Check your connection and try again.'": "'No pudimos conectarnos con BillKarma. Revise su conexión e intente de nuevo.'",
}

# What a statement or a collector's letter is, said the same way on the confirm and results pages
OTHER_DOCUMENTS = {
    "This is your insurance statement, not a bill</h1>": "Este es el estado de cuenta de su seguro, no una factura</h1>",
    "This looks like a debt collector&rsquo;s letter</h1>": "Esta parece una carta de una agencia de cobranza</h1>",
    "It says your share is <strong>": "Dice que a usted le toca pagar <strong>",
    "The hospital sends its own bill. If it&rsquo;s in your plan&rsquo;s network, that bill generally shouldn&rsquo;t ask for more.":
        "El hospital envía su propia factura. Si el hospital está en la red de su plan, por lo general esa factura no debería pedirle más.",
    "Add this statement too, under &ldquo;Have insurance?&rdquo;, and we&rsquo;ll compare them.":
        "Agregue también este estado de cuenta, donde dice &ldquo;¿Tiene seguro?&rdquo;, y los compararemos.",
    "Before you pay, ask the collector to prove the debt. If you write within 30 days of getting its notice, it has to stop collecting until it answers.":
        "Antes de pagar, pida a la agencia que demuestre la deuda. Si le escribe dentro de los 30 días de recibir su aviso, tiene que dejar de cobrarle hasta que responda.",
    ">Write the letter, free</a>": ">Escribir la carta gratis (en inglés)</a>",
    '<a href="/statute-of-limitations">Check if the debt is too old to sue over</a>':
        '<a href="/statute-of-limitations" hreflang="en">Vea si la deuda es demasiado vieja para una demanda</a> (en inglés)',
}

CONFIRM = SPANISH_LAYOUT | OTHER_DOCUMENTS | {
    "{% block title %}Confirm Items - BillKarma{% endblock %}": "{% block title %}Confirme los cargos - BillKarma{% endblock %}",
    '<a href="/scan">Upload</a> / Confirm / Results': '<a href="/es/escanear/">Subir</a> / Confirmar / Resultados',
    "Check what we read from your bill</h1>": "Revise lo que leímos de su factura</h1>",
    "We found {{ data.line_items | length }} line items. Fix anything that&rsquo;s wrong, then see what looks wrong.":
        "Encontramos {{ data.line_items | length }} {{ 'línea' if data.line_items | length == 1 else 'líneas' }}. Corrija lo que hayamos leído mal y después vea qué parece incorrecto en la factura.",
    "This looks like a summary bill</h1>": "Esta parece una factura resumida</h1>",
    '<a class="bk-btn" href="/scan">Check the hospital&rsquo;s bill</a>': '<a class="bk-btn" href="/es/escanear/">Revisar la factura del hospital</a>',
    '<a class="bk-btn-outline" href="/results/{{ data.bill.id }}">See other ways to lower it</a>':
        '<a class="bk-btn-outline" href="/results/{{ data.bill.id }}?lang=es">Ver otras formas de bajarla</a>',
    "We couldn&rsquo;t find billing codes on it, and the check needs them to compare each charge with Medicare. Ask the hospital for the itemized version. Federal law gives you a right to copies of your billing records, and we&rsquo;ll write the request.":
        "No encontramos códigos de facturación, y los necesitamos para comparar cada cargo con Medicare. Pida al hospital la factura detallada (itemized bill). La ley federal le da derecho a recibir copias de sus registros de facturación.",
    """<a class="bk-btn" href="/itemized-bill?provider={{ (data.bill.provider_name or '') | urlencode }}">Request the itemized bill</a>""":
        """<a class="bk-btn" href="/es/guias/como-obtener-factura-detallada-hospital/">Vea cómo pedir la factura detallada</a>
        <p style="margin: 14px 0 0"><a href="/itemized-bill?provider={{ (data.bill.provider_name or '') | urlencode }}" hreflang="en">Escribir la solicitud con nuestra herramienta</a> (en inglés)</p>""",
    "'patient responsibility' if using_patient_basis else 'billed charges'": "'lo que le toca pagar a usted' if using_patient_basis else 'los cargos de la factura'",
    ">Provider:</span>": ">Hospital o proveedor:</span>",
    ">Date:</span> {{ data.bill.bill_date }}": ">Fecha:</span> {{ data.bill.bill_date | fecha }}",
    ">Zip:</span>": ">Código postal:</span>",
    "Do the lines add up?": "¿Coinciden las sumas?",
    "Lines add up to <strong>": "Las líneas suman <strong>",
    "· Bill total: <strong>": "· Total de la factura: <strong>",
    "· Difference: <strong>": "· Diferencia: <strong>",
    "Compared using {{ recon_basis_label }}.": "Comparamos {{ recon_basis_label }}.",
    "The lines are more than 2% off the bill total. Check for a missing or misread line before you continue.":
        "Las líneas y el total de la factura tienen una diferencia de más del 2%. Antes de continuar, revise si falta una línea o si leímos mal alguna.",
    "We didn't see a total for the bill. Check that this matches yours.": "No vimos un total en la factura. Compruebe que esta suma coincida con la suya.",
    "The lines match the bill total.": "Las líneas coinciden con el total de la factura.",
    "Check or fix the {{ data.line_items | length }} lines</summary>":
        "Revisar o corregir {{ 'la línea' if data.line_items | length == 1 else 'las ' ~ (data.line_items | length) ~ ' líneas' }}</summary>",
    ">Item {{ loop.index }}</span>": ">Línea {{ loop.index }}</span>",
    "{% if item.extraction_confidence == 'high' %}OK": "{% if item.extraction_confidence == 'high' %}Bien",
    "{% elif item.extraction_confidence == 'medium' %}Check": "{% elif item.extraction_confidence == 'medium' %}Revisar",
    "{% else %}Low conf.{% endif %}": "{% else %}Poco clara{% endif %}",
    ">CPT</label>": ">Código (CPT)</label>",
    ">Description</label>": ">Descripción</label>",
    'placeholder="Service description"': 'placeholder="Descripción del servicio"',
    ">Billed</label>": ">Cobrado</label>",
    ">You owe</label>": ">Usted debe</label>",
    """transition-colors">
                        Remove
""": """transition-colors">
                        Quitar
""",
    "+ Add item": "+ Agregar una línea",
    "Comparing with Medicare rates for zip code <strong>": "Comparamos con las tarifas de Medicare para el código postal <strong>",
    "Zip code where you were treated</label>": "Código postal (ZIP code) del lugar donde recibió atención</label>",
    "Medicare rates vary by area.": "Las tarifas de Medicare cambian según el área.",
    ">See what looks wrong</span>": ">Ver qué parece incorrecto</span>",
    # Script
    ">New item</span>": ">Línea nueva</span>",
    ">Manual</span>": ">La agregó usted</span>",
    'transition-colors">Remove</button>': 'transition-colors">Quitar</button>',
    "'Analyzing...'": "'Revisando...'",
    "fetch('/api/analyze/' + billId,": "fetch('/api/analyze/' + billId + '?lang=es',",
    r"'We couldn\u2019t check those lines. Please try again.'": "'No pudimos revisar esas líneas. Intente de nuevo.'",
    "window.location.href = '/results/' + billId;": "window.location.href = '/results/' + billId + '?lang=es';",
    "analyzeText.textContent = 'See what looks wrong'": "analyzeText.textContent = 'Ver qué parece incorrecto'",
    "alert(err.message || 'Something went wrong.')":
        "alert(err instanceof TypeError ? 'No pudimos conectarnos con BillKarma. Revise su conexión e intente de nuevo.' : err.message || 'Algo falló.')",
}

RESULTS = SPANISH_LAYOUT | OTHER_DOCUMENTS | {
    "{% if unlocked %}Your Bill Check Report{% else %}Your bill check results{% endif %} - BillKarma":
        "{% if unlocked %}Informe de su factura{% else %}Resultados de su factura{% endif %} - BillKarma",
    '<a href="/scan">Upload</a> / <a href="/confirm/{{ data.bill.id }}">Confirm</a> / Results':
        '<a href="/es/escanear/">Subir</a> / <a href="/confirm/{{ data.bill.id }}?lang=es">Confirmar</a> / Resultados',
    """{% if cs.strong_count %}{{ cs.strong_count }} charge{{ 's' if cs.strong_count != 1 }} on this bill look{{ 's' if cs.strong_count == 1 }} wrong{% else %}{{ issue_count }} charge{{ 's' if issue_count != 1 }} worth questioning{% endif %}""":
        """{% if cs.strong_count == 1 %}1 cargo de esta factura parece incorrecto{% elif cs.strong_count %}{{ cs.strong_count }} cargos de esta factura parecen incorrectos{% else %}{{ issue_count }} cargo{{ 's' if issue_count != 1 }} que vale la pena preguntar{% endif %}""",
    "<h1>We couldn&rsquo;t check the prices on this bill</h1>": "<h1>No pudimos revisar los precios de esta factura</h1>",
    "No billing mistakes found. One more check to do{% else %}Your bill looks clean{% endif %}</h1>":
        "No encontramos errores. Falta una revisión{% else %}No encontramos nada raro en su factura{% endif %}</h1>",
    '<a href="/scan" class="bk-btn bk-btn-block">Check the hospital&rsquo;s bill</a>': '<a href="/es/escanear/" class="bk-btn bk-btn-block">Revisar la factura del hospital</a>',
    "Nothing is billed twice or split up wrongly.{% if cs.info_only %} The hospital&rsquo;s prices are high, but your insurer already cut them.{% endif %} There is nothing to unlock and nothing to pay us.":
        "No hay cargos repetidos ni separados por error.{% if cs.info_only %} Los precios del hospital son altos, pero su seguro ya los rebajó.{% endif %} No hay nada que desbloquear ni que pagarnos.",
    "<span>Billed {{ data.bill.bill_date }}</span>": "<span>Fecha de la factura: {{ data.bill.bill_date | fecha }}</span>",
    "<span>You owe ${{": "<span>Saldo que le cobran: ${{",
    '<a href="/confirm/{{ data.bill.id }}">Something read wrong? Fix it</a>': '<a href="/confirm/{{ data.bill.id }}?lang=es">¿Leímos algo mal? Corríjalo</a>',
    "<strong>Your report is unlocked.</strong> Every flagged charge, the dispute letter and the phone script are below.":
        "<strong>Su informe está desbloqueado.</strong> Abajo están todos los cargos marcados, la carta de disputa y el guion para llamar.",
    "<span>in billing errors we found</span>": "<span>en errores de facturación que encontramos</span>",
    "<span>above typical Medicare pricing (hospitals rarely cut to that)</span>":
        "<span>por encima de lo que suele pagar Medicare (los hospitales rara vez bajan hasta ahí)</span>",
    "<span>charge{{ 's' if issue_count != 1 }} flagged</span>": "<span>cargo{{ 's' if issue_count != 1 }} marcado{{ 's' if issue_count != 1 }}</span>",
    "{% if free_charge and issue_count > 1 %}See the other {{ issue_count - 1 }}, for ${{ report_price }}{% else %}See which charges, for ${{ report_price }}{% endif %}":
        "{% if free_charge and issue_count == 2 %}Ver el otro cargo por ${{ report_price }}{% elif free_charge and issue_count > 2 %}Ver los otros {{ issue_count - 1 }} por ${{ report_price }}{% else %}Ver qué cargos son por ${{ report_price }}{% endif %}",
    "Each charge is counted once, at its largest estimate{% if patient_balance %}, and the total never exceeds what you owe{% endif %}. The hospital decides what it will change.":
        "Cada cargo se cuenta una sola vez, con su cálculo más alto{% if patient_balance %}, y el total nunca pasa de lo que le cobran a usted{% endif %}. El hospital decide qué va a cambiar.",
    ">What we found</h2>": ">Qué encontramos</h2>",
    "{{ reason.label }}: <strong>": "{{ reason.label | es }}: <strong>",
    "Free preview &middot; 1 of {{ issue_count }}": "Muestra gratis &middot; 1 de {{ issue_count }}",
    "<strong>{{ free_charge.description }}</strong>": '<strong lang="en">{{ free_charge.description }}</strong>',
    'Medicare pays ${{ "{:,.2f}".format(free_charge.medicare_rate) }} for {% if (free_charge.units or 1) > 1 %}{{ free_charge.units }} units of {% endif %}this code{% if free_charge.markup %}. This charge is {{ "%.1f" | format(free_charge.markup) }}&times; that{% endif %}.':
        'Medicare paga ${{ "{:,.2f}".format(free_charge.medicare_rate) }} por {% if (free_charge.units or 1) > 1 %}{{ free_charge.units }} unidades de {% endif %}este código{% if free_charge.markup %}. Este cargo es {{ "%.1f" | format(free_charge.markup) }} veces esa cantidad{% endif %}.',
    '<strong>{{ free_charge.reason_label }}.</strong> {{ free_charge.reason_message or "" }}':
        '<strong>{{ free_charge.reason_label | es }}.</strong> {{ (free_charge.reason_message or "") | es }}',
    "{% if free_charge and locked_count %}Unlock the report to see the other {{ locked_count }}, the Medicare rate for each, and what to say to the billing office.{% elif free_charge %}Unlock the report for the amounts, the dispute letter and what to say to the billing office.{% else %}Unlock the report to see the exact charges, the Medicare rate for each, and what to say to the billing office.{% endif %}":
        "{% if free_charge and locked_count %}Desbloquee el informe para ver {{ 'el otro cargo' if locked_count == 1 else 'los otros ' ~ locked_count ~ ' cargos' }}, la tarifa de Medicare de cada uno y qué decir a la oficina de facturación (billing office).{% elif free_charge %}Desbloquee el informe para ver las cantidades, la carta de disputa y qué decir a la oficina de facturación (billing office).{% else %}Desbloquee el informe para ver los cargos exactos, la tarifa de Medicare de cada uno y qué decir a la oficina de facturación (billing office).{% endif %}",
    'aria-label="Flagged charges, hidden until you unlock the report"': 'aria-label="Cargos marcados, ocultos hasta que desbloquee el informe"',
    'Flagged charge {{ loop.index + (1 if free_charge else 0) }}</strong> <span class="bk-muted">&middot; details hidden</span>':
        'Cargo marcado {{ loop.index + (1 if free_charge else 0) }}</strong> <span class="bk-muted">&middot; detalles ocultos</span>',
    "and {{ locked_count - 4 }} more</span>": "y {{ locked_count - 4 }} más</span>",
    ">Charges we flagged</h2>": ">Cargos que marcamos</h2>",
    "<strong>{{ c.description }}</strong>": '{% if c.description == "The whole bill" %}<strong>Toda la factura</strong>{% else %}<strong lang="en">{{ c.description }}</strong>{% endif %}',
    '<span class="bk-charge-date">{{ c.date }}</span>': '<span class="bk-charge-date">{{ c.date | fecha }}</span>',
    'Medicare pays ${{ "{:,.2f}".format(c.medicare_rate) }} for {% if c.units > 1 %}{{ c.units }} units of {% endif %}this code{% if c.markup %}. This charge is {{ "%.1f" | format(c.markup) }}&times; that{% endif %}.':
        'Medicare paga ${{ "{:,.2f}".format(c.medicare_rate) }} por {% if c.units > 1 %}{{ c.units }} unidades de {% endif %}este código{% if c.markup %}. Este cargo es {{ "%.1f" | format(c.markup) }} veces esa cantidad{% endif %}.',
    "<strong>{{ first.label }}.</strong> {{ first.message }}": "<strong>{{ first.label | es }}.</strong> {{ first.message | es }}",
    """{% if first.label_es %}<p class="bk-muted bk-m0 bk-mt-4 bk-text-sm" lang="es">En español: {{ first.label_es }}.</p>{% endif %}""": "",
    "{{ c.reasons | length - 1 }} more reason{{ 's' if c.reasons | length > 2 }}: {{ c.reasons[1:] | map(attribute='label') | join('; ') }}":
        "{{ c.reasons | length - 1 }} {{ 'razones' if c.reasons | length > 2 else 'razón' }} más: {{ c.reasons[1:] | map(attribute='label') | map('es') | join('; ') }}",
    "<strong>{{ r.label }}.</strong> {{ r.message }}": "<strong>{{ r.label | es }}.</strong> {{ r.message | es }}",
    "checked> Include in the letter</label>": "checked> Incluir en la carta</label>",
    """Up to ${{ "{:,.0f}".format(c.savings) }} {{ 'off your share' if has_patient_data else 'off' }}""":
        """Posible reducción: hasta ${{ "{:,.0f}".format(c.savings) }}{{ ' de su parte' if has_patient_data }}""",
    'It doesn&rsquo;t list billing codes, and we need those to compare a charge with what Medicare pays. <a href="/itemized-bill">Ask the hospital for an itemized bill</a>, then check that one. It&rsquo;s free, and they have to give it to you when you ask.':
        'No trae códigos de facturación, y los necesitamos para comparar un cargo con lo que paga Medicare. <a href="/es/guias/como-obtener-factura-detallada-hospital/">Pida al hospital una factura detallada (itemized bill)</a> y después revise esa. Revisarla aquí es gratis, y usted tiene derecho a pedir copias de sus registros de facturación.',
    'We didn&rsquo;t find duplicates or charges far above Medicare rates, so there is nothing to unlock and nothing to pay. If the total still seems wrong, <a href="/itemized-bill">ask the hospital for an itemized bill</a> or <a href="/guides/hospital-payment-plans/">ask about a payment plan</a>.':
        'No encontramos duplicados ni cargos muy por encima de las tarifas de Medicare, así que no hay nada que desbloquear ni que pagarnos. Si el total todavía le parece equivocado, <a href="/es/guias/como-obtener-factura-detallada-hospital/">pida al hospital una factura detallada (itemized bill)</a> o <a href="/es/guias/no-puedo-pagar-factura-medica/">vea qué hacer si no puede pagar</a>.',
    "Your insurer denied part of this. You can appeal it.": "Su seguro negó una parte. Usted puede apelar.",
    "Your statement shows code {{ denial_code }}. That&rsquo;s a decision your plan made, not a hospital price, so it&rsquo;s appealed to the insurer. See what it means and your deadline, free.":
        "Su estado de cuenta muestra el código {{ denial_code }}. Es una decisión de su plan, no un precio del hospital, así que se apela ante el seguro. Vea gratis qué significa y cuál es su fecha límite.",
    """<a href="/appeals/start?code={{ denial_code | urlencode }}" class="bk-btn-outline bk-btn-sm" onclick="bkTrack('results_appeal_link', {code: '{{ denial_code }}'})">Appeal it</a>""":
        """<a href="/es/apelaciones/" class="bk-btn-outline bk-btn-sm" onclick="bkTrack('results_appeal_link', {code: '{{ denial_code }}'})">Apelar</a>""",
    "This bill asks for more than your insurer says you owe</h2>": "Esta factura pide más de lo que su seguro dice que usted debe</h2>",
    'Your insurance statement{% if insurance.eob_date %} dated {{ insurance.eob_date }}{% endif %} says you owe <strong>${{ "{:,.2f}".format(insurance.eob_owed) }}</strong>. This bill asks for <strong>${{ "{:,.2f}".format(insurance.bill_owed) }}</strong>, which is <strong>${{ "{:,.2f}".format(insurance.difference) }} more</strong>. If the hospital is in your insurer&rsquo;s network, it generally can&rsquo;t bill you more than the statement says.':
        'El estado de cuenta de su seguro{% if insurance.eob_date %} con fecha del {{ insurance.eob_date | fecha }}{% endif %} dice que usted debe <strong>${{ "{:,.2f}".format(insurance.eob_owed) }}</strong>. Esta factura pide <strong>${{ "{:,.2f}".format(insurance.bill_owed) }}</strong>, es decir, <strong>${{ "{:,.2f}".format(insurance.difference) }} más</strong>. Si el hospital está en la red de su seguro, por lo general no puede cobrarle más de lo que dice el estado de cuenta.',
    "<strong>Matches your insurance statement.</strong> This bill asks for what your insurer says you owe.":
        "<strong>Coincide con el estado de cuenta de su seguro.</strong> Esta factura pide lo que su seguro dice que usted debe.",
    "Have insurance? Check the bill against your statement": "¿Tiene seguro? Compare la factura con su estado de cuenta",
    "We couldn&rsquo;t find what you owe on that statement. Try a clearer photo of the page that shows it.":
        "No encontramos en ese estado de cuenta cuánto debe usted. Intente con una foto más clara de la página que lo muestra.",
    "Your insurer sends an &ldquo;Explanation of Benefits&rdquo; that says what you owe. Find it in your insurer&rsquo;s app or website under Claims. It&rsquo;s free to add.":
        "Su seguro envía una explicación de beneficios (Explanation of Benefits, EOB) que dice cuánto debe usted. Búsquela en la aplicación o el sitio web de su seguro, en la sección de reclamos (Claims). Agregarla es gratis.",
    "Photos or PDF of your insurance statement": "Fotos o PDF del estado de cuenta de su seguro",
    'class="bk-btn-outline bk-btn-sm">Check my statement</button>': 'class="bk-btn-outline bk-btn-sm">Revisar mi estado de cuenta</button>',
    ". Main phone {{ h.phone }}": ". Teléfono principal: {{ h.phone }}",
    'List prices average {{ "%.1f" | format(h.avg_markup_vs_medicare) }}&times; Medicare{% if h.billing_grade %} (grade {{ h.billing_grade }}){% endif %}.':
        'Sus precios de lista son, en promedio, {{ "%.1f" | format(h.avg_markup_vs_medicare) }} veces lo que paga Medicare{% if h.billing_grade %} (calificación {{ h.billing_grade }}){% endif %}.',
    'This hospital has a financial assistance program. <a href="{{ h.fa_application_url }}" target="_blank" rel="noopener">Apply</a>':
        'Este hospital tiene un programa de asistencia financiera (financial assistance). <a href="{{ h.fa_application_url }}" target="_blank" rel="noopener">Solicitarla</a> (sitio del hospital)',
    "Get the full report: every flagged charge, the letter and the script</h2>": "Reciba el informe completo: cada cargo marcado, la carta y el guion</h2>",
    """<p class="bk-muted bk-m0 bk-mb-12 bk-text-sm" lang="es">En español: la carta de disputa está escrita en inglés, que es el idioma de la oficina de facturación. <a href="/es/guias/como-disputar-factura-medica/">Lea cómo funciona una disputa</a>.</p>""":
        """<p class="bk-muted bk-m0 bk-mb-12 bk-text-sm"><strong>El informe está en español. La carta y el guion están en inglés</strong>, que es el idioma de la oficina de facturación, con una explicación en español de lo que dicen. <a href="/es/guias/como-disputar-factura-medica/">Lea cómo funciona una disputa</a>.</p>""",
    '<p class="bk-decide-label">Bill Check Report</p>': '<p class="bk-decide-label">Informe de su factura (Bill Check Report)</p>',
    "</strong> one time</p>": "</strong> un solo pago</p>",
    "Every flagged charge, with the Medicare rate and why it&rsquo;s flagged": "Cada cargo marcado, con la tarifa de Medicare y por qué lo marcamos",
    "A dispute letter filled in for the charges you pick": "Una carta de disputa en inglés, ya llena con los cargos que usted elija",
    "A phone script for the billing office": "Un guion en inglés para llamar a la oficina de facturación",
    "Yours to keep. You send it, so you stay in control": "El informe es suyo. Usted envía la carta, así que usted tiene el control",
    """In a national survey, <a href="https://doi.org/10.1001/jamahealthforum.2024.2744" target="_blank" rel="noopener">74% of people</a> who contacted a billing office about a mistake got it corrected.""":
        """En una encuesta nacional, el <a href="https://doi.org/10.1001/jamahealthforum.2024.2744" target="_blank" rel="noopener">74% de las personas</a> que se comunicaron con una oficina de facturación por un error lograron que lo corrigieran.""",
    "Please enter a valid email address.</p>": "Escriba un correo electrónico válido.</p>",
    "Checkout isn&rsquo;t available right now. Please try again in a few minutes.": "El pago no está disponible en este momento. Intente de nuevo en unos minutos. No le cobramos nada.",
    'action="/report/checkout"': 'action="/report/checkout?lang=es"',
    '<label for="unlock-email" class="bk-label">Your email</label>': '<label for="unlock-email" class="bk-label">Su correo electrónico</label>',
    'placeholder="you@example.com"': 'placeholder="usted@example.com"',
    "Unlock my report for ${{ report_price }}</button>": "Desbloquear por ${{ report_price }}</button>",
    "Secure payment with Stripe. We email you a private link to your report and use your email for nothing else. No subscription. We can&rsquo;t promise the hospital will lower your bill; the report shows you exactly what to ask for.":
        "Pago seguro con Stripe. Le enviamos por correo electrónico un enlace privado a su informe y no usamos su correo para nada más. El correo llega en inglés; al abrir el enlace, toque “Ver esta página en español”. Sin suscripción. No podemos prometer que el hospital baje su factura; el informe le muestra exactamente qué pedir.",
    # The paid report
    '<p class="bk-label bk-m0 bk-mb-8">Your dispute</p>': '<p class="bk-label bk-m0 bk-mb-8">Su disputa</p>',
    "{{ dispute.title }}": "{{ dispute.title | es }}",
    'You owed ${{ "{:,.2f}".format(dispute.savings.original or 0) }} and now owe ${{ "{:,.2f}".format(dispute.savings.now or 0) }}. That&rsquo;s <strong>${{ "{:,.2f}".format(dispute.savings.saved or 0) }} less</strong>.':
        'Antes debía ${{ "{:,.2f}".format(dispute.savings.original or 0) }} y ahora debe ${{ "{:,.2f}".format(dispute.savings.now or 0) }}. Son <strong>${{ "{:,.2f}".format(dispute.savings.saved or 0) }} menos</strong>.',
    '{{ step.title }} <span class="bk-muted">&middot; {{ step.on }}</span>': '{{ step.title | es }} <span class="bk-muted">&middot; {{ step.on | fecha }}</span>',
    "The date for a reply, <strong>{{ dispute.reply_due }}</strong>, has passed.": "La fecha para recibir una respuesta, <strong>{{ dispute.reply_due | fecha }}</strong>, ya pasó.",
    "Look for a reply by <strong>{{ dispute.reply_due }}</strong>.": "Espere una respuesta a más tardar el <strong>{{ dispute.reply_due | fecha }}</strong>.",
    "{{ dispute.due_note }}": "{{ dispute.due_note | es }}",
    'You&rsquo;ve asked in writing more than once. Your state&rsquo;s attorney general or health department can look into it, and filing is free. For a surprise or out-of-network bill, use the federal <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener">No Surprises Help Desk</a>.':
        'Ya preguntó por escrito más de una vez. El fiscal general (attorney general) o el departamento de salud de su estado pueden investigarlo, y presentar una queja es gratis. Si es una factura sorpresa o de un proveedor fuera de la red, use la línea de ayuda federal <a href="https://www.cms.gov/nosurprises" target="_blank" rel="noopener" lang="en">No Surprises Help Desk</a>.',
    'You can write again and ask them to explain each charge, <a href="/tools/hospital-financial-assistance-calculator/">check if you qualify for financial assistance</a>, or <a href="/guides/hospital-payment-plans/">ask about a payment plan</a>.':
        'Puede escribir otra vez y pedir que expliquen cada cargo, <a href="/es/guias/asistencia-financiera-hospital/">ver cómo pedir asistencia financiera (financial assistance)</a> o <a href="/es/guias/no-puedo-pagar-factura-medica/">leer qué hacer si no puede pagar</a>.',
    "Call the billing office and ask exactly what they need, then send it in writing and keep a copy.":
        "Llame a la oficina de facturación, pregunte exactamente qué necesitan, envíelo por escrito y guarde una copia.",
    'class="bk-btn bk-btn-sm">They replied</button>': 'class="bk-btn bk-btn-sm">Ya respondieron</button>',
    ">Write a follow-up</button>": ">Escribir una carta de seguimiento (en inglés)</button>",
    ">Add a reminder to my calendar</a>": ">Agregar un recordatorio a mi calendario (en inglés)</a>",
    "<strong>Asked them?</strong> Tell us, and we&rsquo;ll show when to follow up.": "<strong>¿Ya lo pidió?</strong> Díganos y le mostraremos cuándo volver a preguntar.",
    ">I called</button>": ">Llamé</button>",
    ">I mailed it</button>": ">La envié por correo</button>",
    ">I emailed it</button>": ">La envié por correo electrónico</button>",
    "What did they say?</label>": "¿Qué le dijeron?</label>",
    ">They lowered the bill</option>": ">Bajaron la factura</option>",
    ">They said no change</option>": ">Dijeron que no habrá cambios</option>",
    ">They need more information</option>": ">Necesitan más información</option>",
    ">They offered a payment plan</option>": ">Ofrecieron un plan de pagos</option>",
    ">Something else</option>": ">Otra cosa</option>",
    "What do you owe now?</label>": "¿Cuánto debe ahora?</label>",
    "When did they reply?</label>": "¿Cuándo respondieron?</label>",
    'class="bk-btn bk-btn-sm">Save</button>': 'class="bk-btn bk-btn-sm">Guardar</button>',
    "We keep this with your bill. The hospital doesn&rsquo;t see it.": "Lo guardamos con su factura. El hospital no lo ve.",
    ">Your next steps</h2>": ">Sus próximos pasos</h2>",
    "Call the billing office and ask for a hold on collections while you dispute.":
        "Llame a la oficina de facturación y pida que detengan el cobro (hold on collections) mientras usted disputa los cargos.",
    "Send the dispute letter below by mail or email and keep a copy.": "Envíe por correo postal o por correo electrónico la carta de disputa que está abajo y guarde una copia.",
    """<li>Follow up in 30 days if you haven&rsquo;t heard back.</li>
        </ol>""": """<li>Si en 30 días no le han respondido, vuelva a escribir o a llamar.</li>
        </ol>
        {% include "es_report_help.html" %}""",
    ">Your dispute letter</h3>": ">Su carta de disputa (en inglés)</h3>",
    "Pre-filled with the charges you checked above, the Medicare rates and the specific errors.":
        "Ya incluye los cargos que usted dejó marcados arriba, las tarifas de Medicare y los errores específicos. Está en inglés porque la lee el hospital.",
    ">Your name</label>": ">Su nombre</label>",
    ">Account #</label>": ">Número de cuenta</label>",
    'placeholder="From your bill"': 'placeholder="Está en su factura"',
    'transition-colors">Write my letter</button>': 'transition-colors">Escribir mi carta</button>',
    "You can change anything. Fill in the parts in [brackets].": "Puede cambiar lo que quiera. Llene las partes entre [corchetes].",
    '<textarea id="letter-text"': '<textarea id="letter-text" lang="en"',
    '<span id="copy-letter-text">Copy</span>': '<span id="copy-letter-text">Copiar</span>',
    ">Print / PDF</button>": ">Imprimir / PDF</button>",
    "<strong>Where to send it.</strong>": "<strong>Adónde enviarla.</strong>",
    "{% if contact.address %}, or {% endif %}": "{% if contact.address %}, o {% endif %}",
    "Check it against your bill first.": "Primero compruebe que coincida con lo que dice su factura.",
    "<strong>Sent it?</strong> Tell us how, and we&rsquo;ll track when a reply is due.": "<strong>¿Ya la envió?</strong> Díganos cómo y le diremos cuándo esperar una respuesta.",
    ">By mail</button>": ">Por correo postal</button>",
    ">By email</button>": ">Por correo electrónico</button>",
    ">On their website</button>": ">En su sitio web</button>",
    ">Your phone script</h3>": ">Su guion para llamar (en inglés)</h3>",
    "What to say when you call the billing office, step by step.": "Qué decir en inglés cuando llame a la oficina de facturación, paso a paso.",
    'transition-colors">Show my script</button>': 'transition-colors">Ver mi guion</button>',
    '<pre id="phone-text"': '<pre id="phone-text" lang="en"',
    ">I made the call</button>": ">Ya llamé</button>",
    ">Email me a copy</h3>": ">Envíeme una copia</h3>",
    "Keep this report in your inbox.": "Guarde este informe en su correo electrónico. La copia llega en inglés.",
    "whitespace-nowrap\">Email report</button>": "whitespace-nowrap\">Enviar</button>",
    "Sent. Check your inbox.": "Enviado. Revise su correo electrónico.",
    "Failed to send.</p>": "No se pudo enviar.</p>",
    '<a href="/scan" class="text-sm text-accent-700 font-medium hover:text-accent-800 transition-colors">Check another bill</a>':
        '<a href="/es/escanear/" class="text-sm text-accent-700 font-medium hover:text-accent-800 transition-colors">Revisar otra factura</a>',
    'transition-colors">My bills</a>': 'transition-colors">Mis facturas</a> (en inglés)',
    # Script
    "'You seem to be offline. Please try again.'": "'Parece que no tiene conexión. Intente de nuevo.'",
    "'Something went wrong. Please try again.'": "'Algo falló. Intente de nuevo.'",
    "'Choose a photo or PDF first.'": "'Primero elija una foto o un PDF.'",
    "'Checking, about a minute...'": "'Revisando, tarda como un minuto...'",
    "'/api/bills/{{ data.bill.id }}/statement'": "'/api/bills/{{ data.bill.id }}/statement?lang=es'",
    "statementBtn.textContent = 'Check my statement'": "statementBtn.textContent = 'Revisar mi estado de cuenta'",
    "'/api/bills/{{ data.bill.id }}/sent'": "'/api/bills/{{ data.bill.id }}/sent?lang=es'",
    "'Enter what you owe now, as a number.'": "'Escriba con un número lo que debe ahora.'",
    "'/api/bills/{{ data.bill.id }}/reply'": "'/api/bills/{{ data.bill.id }}/reply?lang=es'",
    "'Replace the letter below with a follow-up? Your changes will be lost.'": "'¿Reemplazar la carta de abajo con una de seguimiento? Se perderán sus cambios.'",
    "'/api/bills/' + billId + '/follow-up-letter'": "'/api/bills/' + billId + '/follow-up-letter?lang=es'",
    "'Write it again? Your changes to the letter will be lost.'": "'¿Escribirla otra vez? Se perderán los cambios que hizo en la carta.'",
    "'Writing...'": "'Escribiendo...'",
    "'Could not write the letter. Please try again.'": "'No pudimos escribir la carta. Intente de nuevo.'",
    "genBtn.textContent = 'Write my letter'": "genBtn.textContent = 'Escribir mi carta'",
    "'This browser blocks printing. Copy the letter, or open this page in Safari or Chrome.'":
        "'Este navegador no permite imprimir. Copie la carta o abra esta página en Safari o Chrome.'",
    "? 'Copied' : 'Press and hold to copy'": "? 'Copiado' : 'Mantenga presionado para copiar'",
    "label.textContent = 'Copied';": "label.textContent = 'Copiado';",
    "label.textContent = 'Copy';": "label.textContent = 'Copiar';",
    "'Loading...'": "'Cargando...'",
    "'Could not load the script. Please try again.'": "'No pudimos cargar el guion. Intente de nuevo.'",
    "phoneBtn.textContent = 'Show my script'": "phoneBtn.textContent = 'Ver mi guion'",
    "'Please enter a valid email.'": "'Escriba un correo electrónico válido.'",
    "'Sending...'": "'Enviando...'",
    "'/api/email-report'": "'/api/email-report?lang=es'",
    "'We could not send it. Please try again.'": "'No pudimos enviarlo. Intente de nuevo.'",
    "'Failed to send report.'": "'No se pudo enviar el informe.'",
    "sendBtn.textContent = 'Email report'": "sendBtn.textContent = 'Enviar'",
}

CASH_PRICE = {
    ">This hospital posts lower cash prices</h2>": ">Este hospital publica precios más bajos al contado</h2>",
    """You&rsquo;re asked to pay <strong>${{ "{:,.2f}".format(own_price.asked_total) }}</strong> for {{ top.description or top.code }}. The hospital&rsquo;s own price file lists a cash price of""":
        """Le piden <strong>${{ "{:,.2f}".format(own_price.asked_total) }}</strong> por {{ top.description or top.code }}. La lista de precios del propio hospital muestra un precio al contado de""",
    """For {{ own_price.over }} charges you&rsquo;re asked to pay <strong>${{ "{:,.2f}".format(own_price.asked_total) }}</strong>. The hospital&rsquo;s own price file lists cash prices that add up to""":
        """Por {{ own_price.over }} cargos le piden <strong>${{ "{:,.2f}".format(own_price.asked_total) }}</strong>. En la lista de precios del propio hospital, los precios al contado suman""",
    """<th scope="col">Charge</th><th scope="col" class="bk-num">You&rsquo;re asked</th><th scope="col" class="bk-num">Cash price</th>""":
        """<th scope="col">Cargo</th><th scope="col" class="bk-num">Le piden</th><th scope="col" class="bk-num">Precio al contado</th>""",
    "{% if own_price.hidden == 1 %}The other one is{% else %}The other {{ own_price.hidden }} are{% endif %} in the full report.":
        "{% if own_price.hidden == 1 %}El otro está{% else %}Los otros {{ own_price.hidden }} están{% endif %} en el informe completo.",
    """<strong>What to say:</strong> &ldquo;Your price file lists a lower cash price for {{ 'this service' if own_price.over == 1 else 'these services' }}. Can I pay that instead?&rdquo;""":
        """<strong>Qué decir, en inglés:</strong> <span lang="en">&ldquo;Your price file lists a lower cash price for {{ 'this service' if own_price.over == 1 else 'these services' }}. Can I pay that instead?&rdquo;</span> (Su lista de precios muestra un precio al contado más bajo. ¿Puedo pagar ese precio?)""",
    "<strong>Or send this letter</strong>": "<strong>O envíe esta carta (en inglés)</strong>",
    "You can change anything. Fill in the parts in [brackets].": "La carta está en inglés porque la lee la oficina de facturación. Puede cambiar lo que quiera. Complete las partes entre [corchetes].",
    """<textarea id="cash-letter" class""": """<textarea id="cash-letter" lang="en" class""",
    ">Copy the letter</button>": ">Copiar la carta</button>",
    "These prices are for people who pay without insurance, and the hospital decides whether to offer them on a bill it has already sent. If you use insurance, a cash payment may not count toward your deductible.":
        "Estos precios son para quienes pagan sin seguro, y el hospital decide si los ofrece en una factura que ya envió. Si usa su seguro, es posible que un pago al contado no cuente para su deducible.",
    "Open the hospital&rsquo;s price file</a>{% if own_price.source_updated_on %}, dated {{ own_price.source_updated_on }}{% endif %}.":
        "Abrir la lista de precios del hospital</a>{% if own_price.source_updated_on %} (fecha del archivo: {{ own_price.source_updated_on }}){% endif %}.",
    "<li>Each charge above the hospital&rsquo;s own cash price</li>": "<li>Cada cargo que supera el precio al contado del propio hospital</li>",
    "cashCopy.textContent = document.execCommand('copy') ? 'Copied' : 'Press and hold to copy';":
        "cashCopy.textContent = document.execCommand('copy') ? 'Copiado' : 'Mantenga presionado para copiar';",
    "cashCopy.textContent = 'Copied'; }, selectIt);": "cashCopy.textContent = 'Copiado'; }, selectIt);",
}

ASK = {
    """<h1>Ask to pay ${{ "{:,.0f}".format(ask.number) }}, not ${{ "{:,.0f}".format(ask.now) }}</h1>""":
        """<h1>Pida pagar ${{ "{:,.0f}".format(ask.number) }}, no ${{ "{:,.0f}".format(ask.now) }}</h1>""",
    ">Why this number</h2>": ">Por qué esta cantidad</h2>",
    """<td class="bk-wide">You&rsquo;re asked to pay</td>""": """<td class="bk-wide">Le piden pagar</td>""",
    "{% if ask.repeat_count == 1 %}A charge{% else %}{{ ask.repeat_count }} charges{% endif %} billed more than once":
        "{% if ask.repeat_count == 1 %}Un cargo cobrado{% else %}{{ ask.repeat_count }} cargos cobrados{% endif %} más de una vez",
    "{% if ask.cash_count == 1 %}A charge{% else %}{{ ask.cash_count }} charges{% endif %} above the hospital&rsquo;s own cash price":
        "{% if ask.cash_count == 1 %}Un cargo{% else %}{{ ask.cash_count }} cargos{% endif %} por encima del precio al contado del propio hospital",
    "<strong>Ask to pay</strong>": "<strong>Pida pagar</strong>",
    ">See an example report</a>": ">Ver un ejemplo del informe (en inglés)</a>",
    "<li>Send the letter at the top of this page by mail or email and keep a copy.</li>": "<li>Envíe por correo o por email la carta que está al principio de esta página y guarde una copia.</li>",
    ">If they say no: a second letter</h3>": ">Si dicen que no: una segunda carta</h3>",
    """<li>The letter that asks for ${{ "{:,.0f}".format(ask.number) }}, ready to send</li>""": """<li>La carta que pide pagar ${{ "{:,.0f}".format(ask.number) }}, lista para enviar</li>""",
    ">The letter that asks for it</label>": ">La carta que lo pide (en inglés)</label>",
    """<p class="bk-muted bk-m0 bk-mb-8 bk-text-sm">You can change anything. Fill in the parts in [brackets].</p>""":
        """<p class="bk-muted bk-m0 bk-mb-8 bk-text-sm">Está en inglés porque la lee la oficina de facturación. Puede cambiar lo que quiera. Complete las partes entre [corchetes].</p>""",
    "Get the letter, for ${{ report_price }}": "Obtener la carta, por ${{ report_price }}",
    "<strong>Is money tight?</strong> Ask about financial assistance first. It can lower a bill further, sometimes to $0.":
        "<strong>¿Le cuesta pagar?</strong> Pregunte primero por la ayuda económica. Puede bajar más la factura, a veces hasta $0.",
    ">See this hospital&rsquo;s income limits</a>": ">Vea los límites de ingresos de este hospital</a>",
    ">See this hospital&rsquo;s program</a>": ">Ver el programa de este hospital</a>",
    ">See if you may qualify</a>": ">Vea si podría calificar (en inglés)</a>",
    "The hospital decides what it will change. Cash prices are for people who pay without insurance, and paying that way may not count toward your deductible.":
        "El hospital decide qué cambia. Los precios al contado son para quienes pagan sin seguro, y es posible que pagar así no cuente para su deducible.",
    """Get the letter that asks for ${{ "{:,.0f}".format(ask.number) }}, and the full report</h2>""":
        """Obtenga la carta que pide pagar ${{ "{:,.0f}".format(ask.number) }} y el informe completo</h2>""",
    "Open the hospital&rsquo;s price file</a>{% if ask.source_updated_on %}, dated {{ ask.source_updated_on }}{% endif %}.":
        "Abrir la lista de precios del hospital</a>{% if ask.source_updated_on %} (fecha del archivo: {{ ask.source_updated_on }}){% endif %}.",
}

REPORT_PENDING = SPANISH_LAYOUT | {
    "Confirming your payment - BillKarma": "Confirmando su pago - BillKarma",
    "Confirming your payment&hellip;": "Confirmando su pago&hellip;",
    "This usually takes a few seconds. This page refreshes on its own and opens your report as soon as Stripe confirms.":
        "Normalmente tarda unos segundos. Esta página se actualiza sola y abre su informe en cuanto Stripe confirme el pago.",
    'If it doesn&rsquo;t open within a minute, <a href="/results/{{ bill_id }}">go to your results</a> and refresh. You won&rsquo;t be charged twice.':
        'Si no se abre en un minuto, <a href="/results/{{ bill_id }}?lang=es">vaya a sus resultados</a> y actualice la página. No le cobraremos dos veces.',
}

FREE_CARE = {
    ">You may qualify for free or lower-cost care</h2>": ">Es posible que califique para atención gratis o más barata</h2>",
    "In its tax filing for {{ free_care.tax_year }}, this hospital reported income limits for help with bills. With {{ config.FPL_YEAR }} poverty levels, they come to this much a year:":
        "En su declaración de impuestos de {{ free_care.tax_year }}, este hospital informó límites de ingresos para dar ayuda con las facturas. Con los niveles de pobreza de {{ config.FPL_YEAR }}, equivalen a esto por año:",
    "{{ 'person' if row.size == 1 else 'people' }}": "{{ 'persona' if row.size == 1 else 'personas' }}",
    ">People in your home</th>": ">Personas en su hogar</th>",
    ">Free care</th>": ">Atención gratis</th>",
    ">Discounted care</th>": ">Atención con descuento</th>",
    ">See how to apply</a>, before you pay if you can.": ">Vea cómo solicitarla (en inglés)</a>, antes de pagar si puede.",
    "The hospital decides, and it may look at more than income. Limits change, so ask for its current policy.":
        "El hospital decide, y puede fijarse en algo más que los ingresos. Los límites cambian, así que pida la política vigente.",
    ">See its tax filings</a>": ">Ver sus declaraciones de impuestos</a>",
}

TEXT = {"scan.html": SCAN, "paste_bill.html": PASTE, "confirm.html": CONFIRM, "results.html": RESULTS | CASH_PRICE | ASK | FREE_CARE, "report_pending.html": REPORT_PENDING}
