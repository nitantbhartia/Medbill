"""Spanish copy for the /es/ home page, and the reasons a charge is flagged. Machine-drafted: needs native review."""

HOME = {
    "title": "BillKarma en español: revise su factura de hospital",
    "description": "Guías en español sobre cómo pedir su factura detallada, disputar cobros y buscar ayuda financiera. Revisamos su factura con lo que paga Medicare.",
    "h1": "Revise su factura de hospital. Entienda qué puede hacer.",
    "lede": "BillKarma compara cada cargo de su factura de hospital con lo que paga Medicare por el mismo código y marca cargos duplicados y otros puntos que vale la pena preguntar. Revisar su factura es gratis.",
    "cta_text": "Revisar mi factura gratis",
    "cta_url": "/es/escanear/",
    "body": """
<h2>Qué hacemos</h2>
<ol>
    <li><strong>Revisamos su factura (gratis).</strong> Cada línea con un código de facturación se compara con la tarifa de Medicare para ese código. Marcamos cargos duplicados, pruebas cobradas dos veces y niveles de visita altos.</li>
    <li><strong>Le ayudamos a pedir información al hospital primero.</strong> Puede pedir su factura detallada (itemized bill) y preguntar por la asistencia financiera (financial assistance, también llamada charity care) del hospital.</li>
    <li><strong>Si usted lo decide, le damos una carta de disputa y un guion para llamar</strong> a la oficina de facturación del hospital, por $19.99. Usted envía la carta, o en la app de iPhone la enviamos por correo certificado por $14.99.</li>
</ol>

<h2>Lo que no hacemos</h2>
<ul>
    <li>No negociamos por teléfono y no podemos garantizar que el hospital reduzca su factura. El resultado depende del hospital.</li>
    <li>No somos un bufete de abogados y no damos asesoría legal. Si necesita ayuda legal, consulte a un abogado de consumidores o a una organización de asistencia legal.</li>
</ul>

<h2>Qué está en español y qué está en inglés</h2>
<p>La revisión de la factura, los resultados y el informe están en español. <strong>La carta de disputa y el guion para llamar están en inglés</strong>, porque los lee la oficina de facturación del hospital; el informe le explica en español qué dice cada uno. El correo electrónico con el enlace a su informe también llega en inglés.</p>
<p>Los hospitales usan palabras en inglés. Por eso le damos el término en inglés entre paréntesis cuando lo va a necesitar para llamar o escribir.</p>
""",
}

REASON_LABELS_ES = {
    "duplicate_charge": "Cobrado más de una vez",
    "price_markup": "Muy por encima de lo que paga Medicare",
    "upcoding": "El nivel de la visita puede ser más alto que la atención recibida",
    "unbundling": "Cobrado por separado de una prueba que ya lo incluye",
    "quantity_flag": "La cantidad parece incorrecta",
    "benchmark_outlier": "Por encima del cargo típico en su región",
    "eob_mismatch": "No coincide con el estado de cuenta de su seguro (EOB)",
    "bill_above_eob": "Más de lo que su seguro dice que usted debe",
    "insurer_rate": "Por encima de la tarifa contratada de su seguro",
    "quantity_question": "Cantidad que vale la pena preguntar",
    "drug_price": "Precio de un medicamento por el que vale la pena preguntar",
    "equipment_price": "Precio de un equipo por el que vale la pena preguntar",
    "ambulance_price": "Precio de ambulancia por el que vale la pena preguntar",
    "ambulance_question": "Cargos de ambulancia por los que vale la pena preguntar",
    "price_info": "Precio de lista alto, ya con el descuento de su seguro",
    "no_surprises_act": "Puede estar protegido por la Ley No Surprises (No Surprises Act)",
}
