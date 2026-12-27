"""Spanish for sentences that Python writes in English: findings, reasons, timeline steps and error messages.

Each entry is the English sentence as the code writes it, with {placeholders} where a number, date or name goes, and its
Spanish. The findings rules stay the only place that decides anything; this only reads what they wrote. A sentence with no
entry is not guessed at: say() returns None and the page shows the English, labelled. Machine-drafted: needs native review.
"""

import re

import scan_dates
from charge_summary import REASON_LABELS
from es_content import REASON_LABELS_ES

MONTHS = ("enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre")
_MONEY = r"\$\d+(?:,\d{3})*(?:\.\d\d)?"

# What each placeholder may hold. The name ends in a digit when a sentence has two of a kind. Anything else is free text.
KINDS = {"money": _MONEY, "n": r"\d+", "x": r"[\d.]+", "code": r"[A-Z0-9]+", "times": r"twice|\d+ times",
         "paid": rf"{_MONEY} in total \({_MONEY} to the doctor and {_MONEY} to the hospital\)|{_MONEY}",
         # validators/pricing.py says which part is a local rate; the first form above is in findings saved before that
         "rate": rf"{_MONEY} for this in your area(?: \(ZIP \d{{5}}\))?|{_MONEY} for this \(national rate\)"
                 rf"|{_MONEY} in total for this \({_MONEY} to the doctor in your area(?: \(ZIP \d{{5}}\))?, and {_MONEY} to the hospital at the national rate\)"
                 rf"|{_MONEY} in total for this \(national rates: {_MONEY} to the doctor and {_MONEY} to the hospital\)"}

SERVICES = {"assistant surgeon": "cirujano asistente", "anesthesia": "anestesia", "radiology": "radiología",
            "lab or pathology": "laboratorio o patología", "services": "servicios"}

FINDINGS = {
    "{what} looks like it was billed {times} on {date}. Taking one off would lower the charges by {money}.":
        "Parece que “{what}” se cobró {times} {date}. Quitar un cobro bajaría los cargos en {money}.",
    "{what} is billed {times} on {date}. If this test was repeated, the bill should show modifier 91. Ask them to confirm.":
        "“{what}” aparece cobrado {times} {date}. Si la prueba se repitió, la factura debe mostrar el modificador 91 (modifier 91). Pida que lo confirmen.",
    "These procedures ({what}) are typically billed as one bundled code ({bundle}). Billing them separately may have inflated your bill by {money}.":
        "Estos procedimientos ({what}) normalmente se cobran con un solo código que los agrupa ({bundle}). Cobrarlos por separado puede haber aumentado su factura en {money}.",
    "Note: NCCI allows these codes together with a proper modifier (e.g., modifier 59). If the bill shows a modifier, this may be legitimate.":
        "Nota: las reglas de Medicare (NCCI) permiten cobrar estos códigos juntos con un modificador adecuado (por ejemplo, el 59). Si la factura muestra un modificador, el cobro puede ser válido.",
    "You were charged {money} for {what}. Medicare pays {paid} for this in your area. That's {x}× Medicare.":
        "Le cobraron {money} por “{what}”. Medicare paga {paid} por esto en su área. El cobro es {x} veces lo que paga Medicare.",
    "You were charged {money} for {what}. Medicare pays {rate}. That's {x}× Medicare.":
        "Le cobraron {money} por “{what}”. Medicare paga {rate}. El cobro es {x} veces lo que paga Medicare.",
    "About {money1} of what you owe is for {what}, but the total charge of {money2} is {x}× what Medicare pays: {paid}. A high price can raise your share.":
        "Aproximadamente {money1} de lo que usted debe es por “{what}”, pero el cargo total de {money2} es {x} veces lo que paga Medicare: {paid}. Un precio alto puede aumentar la parte que le toca pagar a usted.",
    "About {money1} of what you owe is for {what}, but the total charge of {money2} is {x}× what Medicare pays: {rate}. A high price can raise your share.":
        "Aproximadamente {money1} de lo que usted debe es por “{what}”, pero el cargo total de {money2} es {x} veces lo que paga Medicare: {rate}. Un precio alto puede aumentar la parte que le toca pagar a usted.",
    "You owe {money1} for {what}, but the total charge of {money2} is {x}× what Medicare pays: {paid}. A high price can raise your share.":
        "La factura dice que usted debe {money1} por “{what}”, pero el cargo total de {money2} es {x} veces lo que paga Medicare: {paid}. Un precio alto puede aumentar la parte que le toca pagar a usted.",
    "You owe {money1} for {what}, but the total charge of {money2} is {x}× what Medicare pays: {rate}. A high price can raise your share.":
        "La factura dice que usted debe {money1} por “{what}”, pero el cargo total de {money2} es {x} veces lo que paga Medicare: {rate}. Un precio alto puede aumentar la parte que le toca pagar a usted.",
    "Priced at {x}× Medicare. Your insurer already applied its discount, so this mostly affects the insurer, not you.":
        "El precio es {x} veces lo que paga Medicare. Su seguro ya aplicó su descuento, así que esto afecta sobre todo al seguro, no a usted.",
    "You were billed for a Level {n1} visit ({money1}), but many visits billed at this level are actually Level {n2} ({money2}). Potential overcharge: {money3}.":
        "Le cobraron una visita de nivel {n1} ({money1}), pero muchas visitas cobradas en este nivel son en realidad de nivel {n2} ({money2}). Posible cobro de más: {money3}.",
    "The bill shows a level {n1} ER visit. Level {n2} is for serious cases. Ask the hospital which records support it.":
        "La factura muestra una visita a emergencias de nivel {n1}. El nivel {n2} es para casos graves. Pregunte al hospital qué registros médicos lo respaldan.",
    "This is an informational flag and requires chart-level review.":
        "Este aviso es solo informativo: para saberlo hay que revisar su expediente médico.",
    "Medicare's limit for code {code} is {n1} per day; you were billed {n2}.":
        "El límite de Medicare para el código {code} es {n1} por día; a usted le cobraron {n2}.",
    "You were billed {n} units of code {code}. If fewer were given, ask the hospital to explain.":
        "Le cobraron {n} unidades del código {code}. Si le dieron menos, pida al hospital que lo explique.",
    "You were billed for {n} units of '{what}'. If only 1 was administered, the extra units add {money}.":
        "Le cobraron {n} unidades de “{what}”. Si solo le dieron 1, las unidades adicionales suman {money}.",
    "Your provider charged {money1} for {what}; after insurance, your responsibility is {money2}. The median hospital charge in the {region} dataset is {money3} (based on {sample} bills).":
        "El hospital cobró {money1} por “{what}”; después del seguro, la parte que le toca a usted es {money2}. El cargo mediano de los hospitales en los datos {region} es {money3} (según {sample} facturas).",
    "Your charge of {money1} for {what} is {place} in the {region} dataset. The median hospital charge is {money2} (based on {sample} bills).":
        "Su cargo de {money1} por “{what}” está {place} en los datos {region}. El cargo mediano de los hospitales es {money2} (según {sample} facturas).",
    "Benchmark sample size is limited for this comparison.": "Hay pocos datos para esta comparación.",
    "Your insurance statement and this bill don't add up for '{what}'. The bill charges {money1}, but the statement accounts for {money2}.":
        "El estado de cuenta de su seguro y esta factura no coinciden en “{what}”. La factura cobra {money1}, pero el estado de cuenta explica {money2}.",
    "{payer}'s contracted rate at {hospital} for code {code} is {money1}. This bill asks for {money2}.":
        "La tarifa contratada de {payer} en {hospital} para el código {code} es {money1}. Esta factura pide {money2}.",
    "Other BillKarma users with {payer} paid a median of {money1} for code {code} at {hospital}. This bill asks for {money2}.":
        "Otros usuarios de BillKarma con {payer} pagaron una mediana de {money1} por el código {code} en {hospital}. Esta factura pide {money2}.",
    "Your insurer's statement says you owe {money1} for this care, but this bill asks for {money2}, {money3} more.":
        "El estado de cuenta de su seguro dice que usted debe {money1} por esta atención, pero esta factura pide {money2}, es decir, {money3} más.",
    "The bill shows signs the provider is out of network, so it may be allowed to bill above your share unless the No Surprises Act applies. Ask the billing office to explain the difference in writing.":
        "La factura tiene señales de que el proveedor está fuera de la red (out of network). En ese caso, es posible que pueda cobrarle más que su parte, a menos que aplique la Ley No Surprises (No Surprises Act). Pida a la oficina de facturación que explique la diferencia por escrito.",
    "A provider in your plan's network agreed to accept your plan's allowed amount, so ask the billing office to correct the balance to match the statement or explain the difference in writing.":
        "Un proveedor de la red de su plan aceptó cobrar la cantidad permitida por el plan (allowed amount). Pida a la oficina de facturación que corrija el saldo para que coincida con el estado de cuenta, o que explique la diferencia por escrito.",
    "If this bill covers other visits too, compare only the matching dates.":
        "Si esta factura también incluye otras visitas, compare solo las fechas que coinciden.",
    "This bill shows emergency care from an out-of-network provider. If you have insurance, the No Surprises Act limits what you owe for emergency care to your in-network share, wherever you were treated.":
        "Esta factura muestra atención de emergencia de un proveedor fuera de la red (out-of-network). Si tiene seguro, la Ley No Surprises (No Surprises Act) limita lo que usted debe por la atención de emergencia a la parte que pagaría dentro de la red, sin importar dónde la recibió.",
    "This bill shows an out-of-network air ambulance. If you have insurance, the No Surprises Act limits what you owe to your in-network share.":
        "Esta factura muestra una ambulancia aérea fuera de la red (out-of-network). Si tiene seguro, la Ley No Surprises (No Surprises Act) limita lo que usted debe a la parte que pagaría dentro de la red.",
    "This bill shows out-of-network {services}. If the hospital or surgery center was in your network, the No Surprises Act limits what you owe for these services to your in-network share, even if you signed a form.":
        "Esta factura muestra atención fuera de la red (out-of-network): {services}. Si el hospital o el centro de cirugía estaba en su red, la Ley No Surprises (No Surprises Act) limita lo que usted debe por estos servicios a la parte que pagaría dentro de la red, aunque haya firmado un formulario.",
    "Ask the billing office and your insurer to confirm the claim was handled that way.":
        "Pida a la oficina de facturación y a su seguro que confirmen que el reclamo se procesó así.",
}

DISPUTE = {
    "Waiting for a reply": "Esperando una respuesta",
    "Time to follow up": "Es hora de dar seguimiento",
    "They lowered your bill": "Le bajaron la factura",
    "Your bill is resolved": "Su factura está resuelta",
    "They said no. You still have options.": "Dijeron que no. Todavía tiene opciones.",
    "They need more information": "Necesitan más información",
    "They offered a payment plan": "Le ofrecieron un plan de pagos",
    "They replied": "Le respondieron",
    "Your letter is being printed": "Su carta se está imprimiendo",
    "Your letter is on its way": "Su carta va en camino",
    "Your letter came back": "Su carta fue devuelta",
    "Your dispute": "Su disputa",
    "Time to take it further": "Es hora de dar el siguiente paso",
    "You called the billing office": "Usted llamó a la oficina de facturación",
    "You sent your letter by mail": "Usted envió su carta por correo postal",
    "You sent your letter by email": "Usted envió su carta por correo electrónico",
    "You sent your letter through their website": "Usted envió su carta por el sitio web del hospital",
    "You sent your letter": "Usted envió su carta",
    "They lowered the bill": "Bajaron la factura",
    "They said no change": "Dijeron que no habrá cambios",
    "They asked for more information": "Pidieron más información",
    "Two weeks after your call. This is our suggestion, not a legal deadline.":
        "Dos semanas después de su llamada. Es nuestra sugerencia, no un plazo legal.",
    "Your letter asks for a reply within 30 days. We added 5 for the mail. It's not a legal deadline.":
        "Su carta pide una respuesta en 30 días. Agregamos 5 por el envío. No es un plazo legal.",
    "Your letter asks for a reply within 30 days. It's not a legal deadline.":
        "Su carta pide una respuesta en 30 días. No es un plazo legal.",
}

ERRORS = {
    "Enter the 5-digit ZIP code where you had the care.": "Escriba el código postal (ZIP code) de 5 dígitos del lugar donde recibió atención.",
    "zip_code must be a 5-digit US ZIP code": "Escriba un código postal (ZIP code) de Estados Unidos de 5 dígitos.",
    "That's too much text to check at once. Paste only the charges.": "Es demasiado texto para revisar de una vez. Pegue solo los cargos.",
    "That's a lot of checks in an hour. Wait a bit, then try again.": "Son muchas revisiones en una hora. Espere un poco e intente de nuevo.",
    "We read your charges but couldn't check them. Please try again in a minute.":
        "Leímos sus cargos, pero no pudimos revisarlos. Intente de nuevo en un minuto.",
    "That's more than {n} charges. Check it in two parts.": "Son más de {n} cargos. Revíselos en dos partes.",
    "We couldn't find any charges in that. Each one needs a billing code or a description, and an amount.":
        "No encontramos cargos en ese texto. Cada uno necesita un código de facturación o una descripción, y una cantidad en dólares.",
    "No files uploaded": "No se subió ningún archivo.",
    "Upload at most {n} pages at a time.": "Suba como máximo {n} páginas a la vez.",
    "Please enter a valid email address, or leave it empty.": "Escriba un correo electrónico válido o deje el espacio en blanco.",
    "Too many scans in a short time. Please wait a few minutes and try again.":
        "Demasiadas revisiones en poco tiempo. Espere unos minutos e intente de nuevo.",
    "Too many uploads in a short time. Please wait a few minutes and try again.":
        "Demasiados archivos en poco tiempo. Espere unos minutos e intente de nuevo.",
    "Too many re-checks. Please wait a while and try again.": "Demasiadas revisiones de esta factura. Espere un rato e intente de nuevo.",
    "You've checked {n} documents in the last 24 hours, which is the limit. Try again tomorrow, or email support@billkarma.app if you need more.":
        "Usted revisó {n} documentos en las últimas 24 horas, que es el límite. Intente de nuevo mañana, o escriba a support@billkarma.app si necesita más.",
    "Too many checks from this network in the last 24 hours. Please try again tomorrow.":
        "Demasiadas revisiones desde esta red en las últimas 24 horas. Intente de nuevo mañana.",
    "We're checking a lot of bills right now. Please try again in a few hours.":
        "Estamos revisando muchas facturas en este momento. Intente de nuevo en unas horas.",
    "Unsupported file type '{file}'. Upload images or PDFs only.": "No aceptamos ese tipo de archivo ({file}). Suba solo fotos o PDF.",
    "File '{file}' exceeds {n} MB limit.": "El archivo “{file}” pasa del límite de {n} MB.",
    "One of those pages is larger than {n} MB. Take a new photo of it, or send fewer pages.":
        "Una de esas páginas pesa más de {n} MB. Tome otra foto de ella o envíe menos páginas.",
    "That upload is too large. Send fewer or smaller pages.": "Los archivos pesan demasiado. Envíe menos páginas o páginas más pequeñas.",
    "That PDF has {n1} pages, and we can read up to {n2}. Send only the pages that list charges.":
        "Ese PDF tiene {n1} páginas y podemos leer hasta {n2}. Envíe solo las páginas con la lista de cargos.",
    "That file isn't a readable PDF. Try photos of the pages instead.": "No pudimos abrir ese PDF. Intente con fotos de las páginas.",
    "That file isn't a photo or a PDF. Send photos of the pages, or a PDF.": "Ese archivo no es una foto ni un PDF. Envíe fotos de las páginas o un PDF.",
    "That photo is too large. Try a smaller one.": "Esa foto es demasiado grande. Intente con una más pequeña.",
    "That photo didn't open. Take it again, or choose another one.": "Esa foto no abrió. Tómela otra vez o elija otra.",
    "That photo doesn't show any charges. Take a photo of the bill itself: the page with the amounts, ideally the itemized list of charges.":
        "Esa foto no muestra ningún cargo. Tome una foto de la factura misma: la página con las cantidades, de preferencia la lista detallada de cargos.",
    "The scan could not be read. Try clearer photos.": "No pudimos leer las páginas. Intente con fotos más claras.",
    "We couldn't read that statement. Try clearer photos.": "No pudimos leer ese estado de cuenta. Intente con fotos más claras.",
    "We couldn't check that statement.": "No pudimos revisar ese estado de cuenta.",
    "Scan the bill again together with the statement.": "Suba la factura otra vez, junto con el estado de cuenta.",
    "Bill reading is unavailable right now. Please try again later, or email support@billkarma.app.":
        "La lectura de facturas no está disponible en este momento. Intente más tarde o escriba a support@billkarma.app.",
    "Bill reading is unavailable right now. Please try again later.":
        "La lectura de facturas no está disponible en este momento. Intente más tarde.",
    "We couldn't read that as a medical bill. Try a clearer photo or the PDF of your itemized bill.":
        "No pudimos leer eso como una factura médica. Intente con una foto más clara o con el PDF de su factura detallada (itemized bill).",
    "We read your bill but couldn't check it. Please try again in a minute.": "Leímos su factura, pero no pudimos revisarla. Intente de nuevo en un minuto.",
    "Something went wrong reading your bill. Please try again in a minute.": "Algo falló al leer su factura. Intente de nuevo en un minuto.",
    "We couldn't check those lines. Please try again.": "No pudimos revisar esas líneas. Intente de nuevo.",
    "Amounts must be numbers.": "Las cantidades deben ser números.",
    "A bill can have at most {n} lines.": "Una factura puede tener como máximo {n} líneas.",
    "Keep at least one line on the bill.": "Deje al menos una línea en la factura.",
    "Bill not found": "No encontramos esa factura.",
    "Page not found": "No encontramos esa página.",
    "Access denied for this bill": "Este navegador no tiene permiso para ver esa factura. Ábrala en el mismo teléfono o computadora donde la revisó.",
    "We couldn't find that payment.": "No encontramos ese pago.",
    "Unlock the full report for {money} to see every flagged charge and get the dispute letter and phone script.":
        "Desbloquee el informe completo por {money} para ver cada cargo marcado y recibir la carta de disputa y el guion para llamar.",
    "Tell us first that you sent your letter or called.": "Primero díganos que envió su carta o que llamó.",
    "Enter what you owe now, as a number.": "Escriba con un número lo que debe ahora.",
    "That isn't lower than the {money} on this bill.": "Esa cantidad no es menor que los {money} de esta factura.",
    "Pick what they said.": "Elija qué le dijeron.",
    "Too many email report requests. Please try again later.": "Demasiadas solicitudes de informes por correo. Intente más tarde.",
    "That's all the free reports we can email today. Please try again tomorrow.": "Ya no podemos enviar más informes gratis hoy. Intente de nuevo mañana.",
    "Email delivery failed. Check back later or copy your report manually.": "No pudimos enviar el correo. Intente más tarde o copie el informe usted mismo.",
    "Send your first letter before a follow-up.": "Envíe su primera carta antes de escribir una de seguimiento.",
}


def fecha(value) -> str:
    """'2026-11-03' and '11/03/2026' read '3 de noviembre de 2026'. A date we can't read stays as printed."""
    day = scan_dates.parse(value)
    return f"{day.day} de {MONTHS[day.month - 1]} de {day.year}" if day else str(value or "")


def _what(text: str) -> str:
    if units := re.fullmatch(r"(\d+) units of (.+)", text, re.S):
        return f"{units[1]} unidades de {_what(units[2])}"
    return "este servicio" if text == "this service" else text


def _rate(text: str) -> str:
    for english, spanish in (("in total for this", "en total por esto"), ("national rates:", "tarifas nacionales:"), ("(national rate)", "(tarifa nacional)"),
                             ("at the national rate", "según la tarifa nacional"), ("to the doctor", "al médico"), (", and ", " y "), (" and ", " y "),
                             ("to the hospital", "al hospital"), ("for this", "por esto"), ("in your area", "en su área")):
        text = text.replace(english, spanish)
    return text


VALUES = {
    "what": _what,
    "times": lambda text: "dos veces" if text == "twice" else text.replace("times", "veces"),
    "date": lambda text: "en la misma fecha" if text == "the same date" else f"el {fecha(text)}",
    "paid": lambda text: text.replace("in total", "en total").replace("to the doctor and", "al médico y").replace("to the hospital", "al hospital"),
    "rate": _rate,
    "bundle": lambda text: "solo el de mayor valor" if text == "highest_only" else text,
    "region": lambda text: "nacionales" if text == "national" else f"de la región “{text}”",
    "place": {"above the highest reported price": "por encima del precio más alto reportado",
              "above the 75th percentile": "por encima del percentil 75"}.__getitem__,
    "services": lambda text: " y ".join(SERVICES.get(service, service) for service in text.split(" and ")),
}


def _kind(name: str) -> str:
    return name.rstrip("0123456789")


def _pattern(english: str) -> re.Pattern:
    pieces = re.split(r"\{(\w+)\}", english)
    return re.compile("".join(re.escape(piece) if at % 2 == 0 else f"(?P<{piece}>{KINDS.get(_kind(piece), '.+?')})"
                              for at, piece in enumerate(pieces)) + r"(?=\s|$)", re.S)


_LABELS = {english: REASON_LABELS_ES[kind] for kind, english in REASON_LABELS.items() if REASON_LABELS_ES.get(kind)}
# Longest first, so "They said no. You still have options." is never taken for a shorter sentence it starts with.
_SENTENCES = [(_pattern(english), spanish) for english, spanish in
              sorted({**_LABELS, **FINDINGS, **DISPUTE, **ERRORS}.items(), key=lambda pair: -len(pair[0]))]


def say(english: str) -> str | None:
    """The Spanish for one or more sentences we know, or None when any part of it is new to us."""
    rest, spanish = (english or "").strip(), []
    while rest:
        found = next(((match, text) for pattern, text in _SENTENCES if (match := pattern.match(rest))), None)
        if not found:
            return None
        match, text = found
        spanish.append(text.format(**{name: VALUES.get(_kind(name), str)(value) for name, value in match.groupdict().items()}))
        rest = rest[match.end():].strip()
    return " ".join(spanish) or None
