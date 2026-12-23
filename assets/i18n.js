/* Toolmint i18n — language selector. English is the source text in HTML;
   other languages translate UI chrome, categories, tool names/descriptions,
   FAQ templates and common buttons/labels. Meta tags stay English for SEO. */
(function(){
"use strict";
var KT_I18N = window.KT_I18N = {};
function def(code,data){KT_I18N[code]=data;}

function store(el){
  if(el.dataset.ktOrig===undefined) el.dataset.ktOrig=el.textContent;
  if(el.placeholder!==undefined && el.dataset.ktOrigPh===undefined) el.dataset.ktOrigPh=el.placeholder;
}
function apply(lang){
  var d=KT_I18N[lang];
  document.documentElement.lang=lang;
  document.documentElement.dir=(lang==='ar')?'rtl':'ltr';
  try{localStorage.setItem('kt-lang',lang);}catch(e){}
  var sel=document.getElementById('langSel'); if(sel) sel.value=lang;
  // UI strings
  document.querySelectorAll('[data-i18n]').forEach(function(el){
    store(el);
    var key=el.getAttribute('data-i18n'), txt=null;
    if(d&&d.ui&&d.ui[key]) txt=d.ui[key];
    if(txt){
      if(el.dataset.count) txt=txt.replace('{n}',el.dataset.count);
      if(el.dataset.nameSlug&&d.tools&&d.tools[el.dataset.nameSlug]) txt=txt.replace('{name}',d.tools[el.dataset.nameSlug][0]);
      el.textContent=txt;
    } else el.textContent=el.dataset.ktOrig;
  });
  // placeholders
  document.querySelectorAll('[data-i18n-ph]').forEach(function(el){
    store(el);
    var key=el.getAttribute('data-i18n-ph');
    el.placeholder=(d&&d.ui&&d.ui[key])?d.ui[key]:el.dataset.ktOrigPh;
  });
  // categories
  document.querySelectorAll('[data-i18n-cat]').forEach(function(el){
    store(el);
    var c=el.getAttribute('data-i18n-cat');
    el.textContent=(d&&d.cats&&d.cats[c])?d.cats[c]:el.dataset.ktOrig;
  });
  // tool names / descriptions
  document.querySelectorAll('[data-tool]').forEach(function(el){
    store(el);
    var slug=el.getAttribute('data-tool'), part=el.getAttribute('data-part')==='desc'?1:0;
    el.textContent=(d&&d.tools&&d.tools[slug])?d.tools[slug][part]:el.dataset.ktOrig;
  });
  // common buttons & labels (exact match on original English)
  document.querySelectorAll('button,label').forEach(function(el){
    if(el.id==='themeBtn')return;
    if(el.children.length)return;
    store(el);
    var orig=el.dataset.ktOrig.trim();
    el.textContent=(d&&d.common&&d.common[orig])?d.common[orig]:el.dataset.ktOrig;
  });
  // document title on tool pages (keep brand)
  var h1=document.querySelector('[data-tool][data-part="name"]');
  if(h1&&document.title.indexOf('| Toolmint')>-1){
    if(!document.documentElement.dataset.ktTitle) document.documentElement.dataset.ktTitle=document.title;
    document.title=(lang==='en')?document.documentElement.dataset.ktTitle:
      h1.textContent+' | Toolmint';
  }
}
window.ktSetLang=apply;
document.addEventListener('DOMContentLoaded',function(){
  var sel=document.getElementById('langSel');
  var saved=null; try{saved=localStorage.getItem('kt-lang');}catch(e){}
  var lang=(saved&&KT_I18N[saved])?saved:'en';
  if(sel) sel.addEventListener('change',function(){apply(sel.value);});
  apply(lang);
});
})();

var KT_I18N = window.KT_I18N;
/* ---- Spanish ---- */
KT_I18N.es={
ui:{all_tools:"Todas las herramientas",about:"Acerca de",home:"Inicio",privacy:"Privacidad",contact:"Contacto",terms:"Términos",cookies:"Cookies",disclaimer:"Aviso legal",consent_text:"Usamos cookies para mejorar tu experiencia y, si hay anuncios, mostrar publicidad relevante. Al usar Toolmint aceptas nuestras políticas de",consent_and:"y",consent_policy:".",consent_ok:"Entendido",
footer_text:"herramientas gratuitas que funcionan en tu navegador. Tus archivos y textos nunca salen de tu dispositivo.",
made:"Hecho para todos",pill:"{n} herramientas gratis · Sin registro · 100% privado",
hero1:"Herramientas gratuitas,",hero2:"simplemente hermosas.",
hero_p:"Probadores de teclado y micrófono, calculadoras, herramientas de imágenes y PDF y utilidades para desarrolladores — todo gratis, en tu navegador. Tus archivos nunca se suben.",
search_ph:"🔍 Buscar herramientas… (ej. teclado, PDF, préstamo)",
why:"¿Por qué Toolmint?",why1t:"Privado por diseño",why1p:"Todo funciona en tu dispositivo. Fotos, PDF y textos nunca salen de tu teléfono o computadora.",
why2t:"Rápido y gratis",why2p:"Sin registro, sin esperas, sin pagos. Abre una herramienta y úsala en segundos.",
why3t:"Para todos, en todo el mundo",why3p:"Probadores, calculadoras y herramientas de imágenes y PDF que funcionan en cualquier teléfono o computadora.",
related:"Herramientas relacionadas",faq_how:"Cómo usar {name}",
faq_how_p:"Abre esta página, usa la herramienta de arriba y obtén tu resultado al instante. Sin registro, sin instalación y sin pagar nada.",
faq_free:"¿Es gratis y privado?",
faq_free_p:"Sí. {name} es completamente gratis y funciona 100% en tu navegador. Tu texto, fotos y archivos nunca se suben a un servidor.",
faq_phone:"¿Funciona en mi teléfono?",
faq_phone_p:"Sí, esta herramienta es compatible con móviles y funciona en Android, iPhone, tabletas y computadoras.",
search_btn:"Buscar",palette_ph:"Buscar 41 herramientas…",palette_hint:"↑↓ para navegar · Enter para abrir",popular:"Populares",trust_noup:"Sin subidas",trust_instant:"Resultados al instante",trust_offline:"Funciona sin conexión",stat_lang:"8 idiomas",badge_free:"Gratis para siempre",badge_private:"100% privado — sin subidas",badge_nosignup:"Sin registro",foot_cats:"Categorías",foot_popular:"Herramientas populares",foot_company:"Empresa",catdesc_testers:"Comprueba tu teclado, ratón, micrófono, cámara, pantalla y altavoces en segundos.",catdesc_dev:"Codifica, formatea, genera y convierte: las utilidades que los desarrolladores usan a diario.",catdesc_calc:"Préstamos, descuentos, edad, IMC y más, calculado al instante mientras escribes.",catdesc_img:"Comprime, redimensiona y convierte imágenes y PDF, sin subir nada.",install:"Instalar app"},
cats:{"Testers":"Probadores","Developer & Text":"Desarrolladores y texto","Calculators":"Calculadoras","Images & Documents":"Imágenes y documentos"},
common:{Copy:"Copiar",Clear:"Borrar",Reset:"Restablecer",Calculate:"Calcular",Generate:"Generar",Convert:"Convertir",Stop:"Detener",Encode:"Codificar",Decode:"Decodificar",Result:"Resultado",Text:"Texto","Choose image":"Elige una imagen",Amount:"Cantidad",From:"Desde",To:"Hasta","Copy Result":"Copiar resultado","Copy Text":"Copiar texto","Download PNG":"Descargar PNG","Generate QR":"Generar QR",Format:"Formato",Preview:"Vista previa",Now:"Ahora","Start Test":"Iniciar prueba","Start Camera":"Iniciar cámara","Start Microphone":"Iniciar micrófono","Take Snapshot":"Tomar foto","New Text":"Nuevo texto","Your text":"Tu texto","Choose photo":"Elige una foto","Choose images":"Elige imágenes","Make PDF":"Crear PDF","Merge PDFs":"Unir PDF","Extract Pages":"Extraer páginas","Copy Emojis":"Copiar emojis","Your emojis":"Tus emojis","⌫ Backspace":"⌫ Borrar","Convert & Download":"Convertir y descargar","Compress & Download":"Comprimir y descargar","Resize & Download":"Redimensionar y descargar","Calculate Age":"Calcular edad","Calculate BMI":"Calcular IMC",Start:"Iniciar",Pause:"Pausar",Lap:"Vuelta","Start Timer":"Iniciar temporizador","Date of birth":"Fecha de nacimiento","Start date":"Fecha inicial","End date":"Fecha final",Value:"Valor",Size:"Tamaño",Type:"Tipo",Angle:"Ángulo","How many?":"¿Cuántos?","Copy All":"Copiar todo","Copy CSS":"Copiar CSS","🎲 Random":"🎲 Aleatorio"},
tools:{
"keyboard-tester":["Probador de teclado","Prueba cada tecla de tu teclado en línea y detecta teclas dañadas o atascadas."],
"mouse-tester":["Probador de ratón y CPS","Prueba los botones, la rueda y la velocidad de clic (CPS) de tu ratón."],
"mic-tester":["Probador de micrófono","Prueba tu micrófono, mira el nivel de volumen y graba tu voz. Nada se sube."],
"webcam-tester":["Probador de cámara web","Prueba tu cámara en línea y toma una foto. Nada se sube."],
"screen-test":["Prueba de píxeles y color","Busca píxeles muertos o atascados con colores a pantalla completa."],
"speaker-test":["Prueba de altavoces","Prueba altavoces o auriculares izquierdo y derecho con tonos."],
"internet-speed-test":["Prueba de velocidad y ping","Prueba rápida de ping y velocidad de descarga en tu navegador."],
"typing-speed-test":["Prueba de velocidad de escritura","Mide tu velocidad en palabras por minuto y tu precisión."],
"reaction-time-test":["Prueba de tiempo de reacción","Mide tu velocidad de reacción en milisegundos."],
"spacebar-counter":["Contador de barra espaciadora","Cuenta pulsaciones de la barra espaciadora por segundo."],
"base64":["Base64 codificar / decodificar","Codifica texto a Base64 o decodifícalo en línea."],
"json-formatter":["Formateador JSON","Formatea, embellece, minimiza y valida JSON gratis."],
"url-encode":["URL codificar / decodificar","Codifica o decodifica URL y parámetros de consulta."],
"password-generator":["Generador de contraseñas","Genera contraseñas seguras con letras, números y símbolos."],
"qr-code-generator":["Generador de códigos QR","Crea códigos QR para enlaces, texto y Wi-Fi. Descarga en PNG."],
"word-counter":["Contador de palabras","Cuenta palabras, caracteres, frases y párrafos."],
"case-converter":["Convertidor de mayúsculas","Convierte texto a MAYÚSCULAS, minúsculas y más."],
"lorem-ipsum":["Generador Lorem Ipsum","Genera texto de relleno Lorem Ipsum."],
"color-picker":["Selector de color","Elige colores y convierte entre HEX, RGB y HSL."],
"gradient-generator":["Generador de degradados CSS","Crea degradados CSS hermosos y copia el código."],
"hash-generator":["Generador de hash (SHA-256)","Genera hashes SHA-1, SHA-256, SHA-384 y SHA-512."],
"uuid-generator":["Generador UUID","Genera identificadores UUID v4 al instante."],
"timestamp-converter":["Convertidor de marcas de tiempo","Convierte marcas Unix a fechas y viceversa."],
"markdown-preview":["Vista previa Markdown","Escribe Markdown y mira la vista previa HTML en vivo."],
"html-entity":["Codificador de entidades HTML","Codifica caracteres especiales a entidades HTML."],
"loan-calculator":["Calculadora de préstamos","Calcula la cuota mensual, el interés total y el pago total."],
"discount-calculator":["Calculadora de descuentos","Calcula el precio con descuento y cuánto ahorras."],
"percentage-calculator":["Calculadora de porcentajes","Porcentaje de un número, aumento y disminución."],
"age-calculator":["Calculadora de edad","Calcula tu edad exacta desde tu fecha de nacimiento."],
"bmi-calculator":["Calculadora de IMC","Calcula tu índice de masa corporal desde altura y peso."],
"unit-converter":["Convertidor de unidades","Convierte longitud, peso y temperatura."],
"currency-converter":["Convertidor de moneda","Convierte monedas con tu propio tipo de cambio."],
"date-difference":["Calculadora de diferencia de fechas","¿Cuántos días hay entre dos fechas?"],
"stopwatch-timer":["Cronómetro y temporizador","Cronómetro en línea con vueltas y temporizador con alarma."],
"passport-photo":["Foto de pasaporte (35×45 mm)","Crea una foto de pasaporte 35×45 mm y descárgala."],
"image-compressor":["Compresor de imágenes","Comprime imágenes JPG/PNG sin subirlas."],
"image-resizer":["Redimensionador de imágenes","Cambia el tamaño de imágenes en píxeles exactos."],
"image-to-pdf":["Convertidor de imagen a PDF","Convierte imágenes JPG/PNG a PDF sin subirlas."],
"pdf-tools":["Unir y dividir PDF","Une PDF en uno o extrae páginas, en tu navegador."],
"emoji-picker":["Selector de emojis","Elige emojis y cópialos al instante."],
"image-converter":["Convertidor de formato de imagen","Convierte entre JPG, PNG y WebP sin subir."]}};

/* ---- French ---- */
KT_I18N.fr={
ui:{all_tools:"Tous les outils",about:"À propos",home:"Accueil",privacy:"Confidentialité",contact:"Contact",terms:"Conditions",cookies:"Cookies",disclaimer:"Avertissement",consent_text:"Nous utilisons des cookies pour améliorer votre expérience et, si les annonces sont activées, afficher de la publicité pertinente. En utilisant Toolmint, vous acceptez nos politiques de",consent_and:"et de",consent_policy:".",consent_ok:"Compris",
footer_text:"outils gratuits qui fonctionnent dans votre navigateur. Vos fichiers et textes ne quittent jamais votre appareil.",
made:"Fait pour tout le monde",pill:"{n} outils gratuits · Sans inscription · 100 % privé",
hero1:"Des outils gratuits,",hero2:"tout simplement beaux.",
hero_p:"Testeurs de clavier et micro, calculatrices, outils image et PDF, utilitaires pour développeurs — tout est gratuit, dans votre navigateur. Vos fichiers ne sont jamais envoyés.",
search_ph:"🔍 Rechercher un outil… (ex. clavier, PDF, prêt)",
why:"Pourquoi Toolmint ?",why1t:"Privé par conception",why1p:"Tout fonctionne sur votre appareil. Photos, PDF et textes ne quittent jamais votre téléphone ou ordinateur.",
why2t:"Rapide et gratuit",why2p:"Sans inscription, sans attente, sans paiement. Ouvrez un outil et utilisez-le en quelques secondes.",
why3t:"Pour tout le monde, partout",why3p:"Testeurs, calculatrices et outils image/PDF qui marchent sur tout téléphone ou ordinateur.",
related:"Outils similaires",faq_how:"Comment utiliser {name}",
faq_how_p:"Ouvrez cette page, utilisez l'outil ci-dessus et obtenez votre résultat instantanément. Sans inscription ni installation.",
faq_free:"Est-ce gratuit et privé ?",
faq_free_p:"Oui. {name} est entièrement gratuit et fonctionne 100 % dans votre navigateur. Rien n'est envoyé à un serveur.",
faq_phone:"Est-ce que ça marche sur mon téléphone ?",
faq_phone_p:"Oui, cet outil est adapté aux mobiles : Android, iPhone, tablettes et ordinateurs.",
search_btn:"Rechercher",palette_ph:"Rechercher parmi 41 outils…",palette_hint:"↑↓ pour naviguer · Entrée pour ouvrir",popular:"Populaire",trust_noup:"Aucun envoi",trust_instant:"Résultats instantanés",trust_offline:"Fonctionne hors ligne",stat_lang:"8 langues",badge_free:"Gratuit pour toujours",badge_private:"100 % privé — aucun envoi",badge_nosignup:"Sans inscription",foot_cats:"Catégories",foot_popular:"Outils populaires",foot_company:"Entreprise",catdesc_testers:"Testez votre clavier, souris, micro, caméra, écran et haut-parleurs en quelques secondes.",catdesc_dev:"Encoder, formater, générer et convertir : les utilitaires du quotidien des développeurs.",catdesc_calc:"Prêts, remises, âge, IMC et plus, calculés instantanément pendant la saisie.",catdesc_img:"Compressez, redimensionnez et convertissez images et PDF, sans rien envoyer.",install:"Installer l'app"},
cats:{"Testers":"Testeurs","Developer & Text":"Développeurs et texte","Calculators":"Calculatrices","Images & Documents":"Images et documents"},
common:{Copy:"Copier",Clear:"Effacer",Reset:"Réinitialiser",Calculate:"Calculer",Generate:"Générer",Convert:"Convertir",Stop:"Arrêter",Encode:"Encoder",Decode:"Décoder",Result:"Résultat",Text:"Texte","Choose image":"Choisir une image",Amount:"Montant",From:"De",To:"À","Copy Result":"Copier le résultat","Copy Text":"Copier le texte","Download PNG":"Télécharger PNG","Generate QR":"Générer le QR",Format:"Format",Preview:"Aperçu",Now:"Maintenant","Start Test":"Démarrer le test","Start Camera":"Démarrer la caméra","Start Microphone":"Démarrer le micro","Take Snapshot":"Prendre une photo","New Text":"Nouveau texte","Your text":"Votre texte","Choose photo":"Choisir une photo","Choose images":"Choisir des images","Make PDF":"Créer le PDF","Merge PDFs":"Fusionner les PDF","Extract Pages":"Extraire les pages","Copy Emojis":"Copier les emojis","Your emojis":"Vos emojis","⌫ Backspace":"⌫ Retour","Convert & Download":"Convertir et télécharger","Compress & Download":"Compresser et télécharger","Resize & Download":"Redimensionner et télécharger","Calculate Age":"Calculer l'âge","Calculate BMI":"Calculer l'IMC",Start:"Démarrer",Pause:"Pause",Lap:"Tour","Start Timer":"Démarrer le minuteur","Date of birth":"Date de naissance","Start date":"Date de début","End date":"Date de fin",Value:"Valeur",Size:"Taille",Type:"Type",Angle:"Angle","How many?":"Combien ?","Copy All":"Tout copier","Copy CSS":"Copier le CSS","🎲 Random":"🎲 Aléatoire"},
tools:{
"keyboard-tester":["Testeur de clavier","Testez chaque touche de votre clavier en ligne."],
"mouse-tester":["Testeur de souris et CPS","Testez les boutons, la molette et la vitesse de clic."],
"mic-tester":["Testeur de microphone","Testez votre micro, voyez le volume et enregistrez votre voix."],
"webcam-tester":["Testeur de webcam","Testez votre caméra en ligne et prenez une photo."],
"screen-test":["Test pixels morts et couleur","Cherchez les pixels morts avec des couleurs plein écran."],
"speaker-test":["Test haut-parleurs","Testez les canaux gauche et droit avec des tonalités."],
"internet-speed-test":["Test de débit et ping","Test rapide de ping et de téléchargement."],
"typing-speed-test":["Test de vitesse de frappe","Mesurez vos mots par minute et votre précision."],
"reaction-time-test":["Test de temps de réaction","Mesurez votre réaction en millisecondes."],
"spacebar-counter":["Compteur de barre d'espace","Comptez les appuis sur la barre d'espace par seconde."],
"base64":["Base64 encoder / décoder","Encodez du texte en Base64 ou décodez-le."],
"json-formatter":["Formateur JSON","Formatez, embellissez et validez du JSON."],
"url-encode":["URL encoder / décoder","Encodez ou décodez des URL."],
"password-generator":["Générateur de mots de passe","Créez des mots de passe forts et aléatoires."],
"qr-code-generator":["Générateur de QR code","Créez des QR codes et téléchargez en PNG."],
"word-counter":["Compteur de mots","Comptez mots, caractères, phrases et paragraphes."],
"case-converter":["Convertisseur de casse","MAJUSCULES, minuscules, Titre et plus."],
"lorem-ipsum":["Générateur Lorem Ipsum","Générez du texte de remplissage."],
"color-picker":["Sélecteur de couleur","Choisissez des couleurs, convertissez HEX, RGB, HSL."],
"gradient-generator":["Générateur de dégradés CSS","Créez de beaux dégradés et copiez le code."],
"hash-generator":["Générateur de hash (SHA-256)","Hashes SHA-1, SHA-256, SHA-384, SHA-512."],
"uuid-generator":["Générateur UUID","Générez des UUID v4 instantanément."],
"timestamp-converter":["Convertisseur de timestamp","Convertissez les timestamps Unix en dates."],
"markdown-preview":["Aperçu Markdown","Écrivez du Markdown, voyez l'aperçu HTML."],
"html-entity":["Encodeur d'entités HTML","Encodez les caractères spéciaux en entités HTML."],
"loan-calculator":["Calculatrice de prêt","Mensualité, intérêts totaux et paiement total."],
"discount-calculator":["Calculatrice de remise","Prix après remise et économies."],
"percentage-calculator":["Calculatrice de pourcentage","Pourcentage, augmentation et diminution."],
"age-calculator":["Calculatrice d'âge","Âge exact depuis la date de naissance."],
"bmi-calculator":["Calculatrice IMC","Indice de masse corporelle depuis taille et poids."],
"unit-converter":["Convertisseur d'unités","Longueur, poids et température."],
"currency-converter":["Convertisseur de devises","Convertissez avec votre propre taux de change."],
"date-difference":["Différence entre dates","Combien de jours entre deux dates ?"],
"stopwatch-timer":["Chronomètre et minuteur","Chronomètre en ligne avec tours et compte à rebours avec alarme."],
"passport-photo":["Photo de passeport (35×45 mm)","Créez une photo 35×45 mm et téléchargez-la."],
"image-compressor":["Compresseur d'images","Compressez JPG/PNG sans envoi."],
"image-resizer":["Redimensionneur d'images","Redimensionnez en pixels exacts."],
"image-to-pdf":["Image vers PDF","Convertissez JPG/PNG en PDF sans envoi."],
"pdf-tools":["Fusionner et diviser PDF","Fusionnez des PDF ou extrayez des pages."],
"emoji-picker":["Sélecteur d'emojis","Choisissez et copiez des emojis."],
"image-converter":["Convertisseur de format d'image","Convertissez entre JPG, PNG et WebP."]}};

/* ---- German ---- */
KT_I18N.de={
ui:{all_tools:"Alle Tools",about:"Über uns",home:"Start",privacy:"Datenschutz",contact:"Kontakt",terms:"AGB",cookies:"Cookies",disclaimer:"Haftungsausschluss",consent_text:"Wir verwenden Cookies, um dein Erlebnis zu verbessern und, falls Werbung aktiviert ist, relevante Anzeigen zu zeigen. Mit der Nutzung von Toolmint stimmst du unseren Richtlinien zu",consent_and:"und",consent_policy:"zu.",consent_ok:"Verstanden",
footer_text:"kostenlose Online-Tools, die in deinem Browser laufen. Deine Dateien und Texte verlassen dein Gerät nie.",
made:"Für alle gemacht",pill:"{n} kostenlose Tools · Keine Anmeldung · 100 % privat",
hero1:"Kostenlose Online-Tools,",hero2:"wunderschön einfach.",
hero_p:"Tastatur- und Mikrofontester, Rechner, Bild- und PDF-Tools und Entwickler-Utilities — alles kostenlos, in deinem Browser. Deine Dateien werden nie hochgeladen.",
search_ph:"🔍 Tools suchen… (z. B. Tastatur, PDF, Kredit)",
why:"Warum Toolmint?",why1t:"Privat von Grund auf",why1p:"Alles läuft auf deinem Gerät. Fotos, PDFs und Texte verlassen dein Handy oder deinen Computer nie.",
why2t:"Schnell & kostenlos",why2p:"Keine Anmeldung, kein Warten, keine Zahlung. Tool öffnen und in Sekunden nutzen.",
why3t:"Für alle, weltweit",why3p:"Tester, Rechner und Bild-/PDF-Tools für jedes Handy und jeden Computer.",
related:"Ähnliche Tools",faq_how:"So nutzt du {name}",
faq_how_p:"Öffne diese Seite, nutze das Tool oben und erhalte dein Ergebnis sofort. Keine Anmeldung, keine Installation.",
faq_free:"Ist es kostenlos und privat?",
faq_free_p:"Ja. {name} ist komplett kostenlos und läuft zu 100 % in deinem Browser. Nichts wird auf einen Server hochgeladen.",
faq_phone:"Funktioniert es auf meinem Handy?",
faq_phone_p:"Ja, dieses Tool ist mobilfreundlich: Android, iPhone, Tablets und Computer.",
search_btn:"Suchen",palette_ph:"41 Tools durchsuchen…",palette_hint:"↑↓ zum Navigieren · Enter zum Öffnen",popular:"Beliebt",trust_noup:"Keine Uploads",trust_instant:"Sofortige Ergebnisse",trust_offline:"Funktioniert offline",stat_lang:"8 Sprachen",badge_free:"Für immer kostenlos",badge_private:"100 % privat — keine Uploads",badge_nosignup:"Keine Anmeldung",foot_cats:"Kategorien",foot_popular:"Beliebte Tools",foot_company:"Unternehmen",catdesc_testers:"Prüfe Tastatur, Maus, Mikrofon, Kamera, Bildschirm und Lautsprecher in Sekunden.",catdesc_dev:"Kodieren, formatieren, generieren und konvertieren – die täglichen Helfer für Entwickler.",catdesc_calc:"Kredite, Rabatte, Alter, BMI und mehr – sofort berechnet beim Tippen.",catdesc_img:"Bilder und PDFs komprimieren, skalieren und konvertieren – ganz ohne Upload.",install:"App installieren"},
cats:{"Testers":"Tester","Developer & Text":"Entwickler & Text","Calculators":"Rechner","Images & Documents":"Bilder & Dokumente"},
common:{Copy:"Kopieren",Clear:"Löschen",Reset:"Zurücksetzen",Calculate:"Berechnen",Generate:"Erstellen",Convert:"Umwandeln",Stop:"Stopp",Encode:"Kodieren",Decode:"Dekodieren",Result:"Ergebnis",Text:"Text","Choose image":"Bild wählen",Amount:"Betrag",From:"Von",To:"Nach","Copy Result":"Ergebnis kopieren","Copy Text":"Text kopieren","Download PNG":"PNG herunterladen","Generate QR":"QR erstellen",Format:"Format",Preview:"Vorschau",Now:"Jetzt","Start Test":"Test starten","Start Camera":"Kamera starten","Start Microphone":"Mikrofon starten","Take Snapshot":"Foto aufnehmen","New Text":"Neuer Text","Your text":"Dein Text","Choose photo":"Foto wählen","Choose images":"Bilder wählen","Make PDF":"PDF erstellen","Merge PDFs":"PDFs zusammenführen","Extract Pages":"Seiten extrahieren","Copy Emojis":"Emojis kopieren","Your emojis":"Deine Emojis","⌫ Backspace":"⌫ Löschen","Convert & Download":"Umwandeln & herunterladen","Compress & Download":"Komprimieren & herunterladen","Resize & Download":"Größe ändern & herunterladen","Calculate Age":"Alter berechnen","Calculate BMI":"BMI berechnen",Start:"Start",Pause:"Pause",Lap:"Runde","Start Timer":"Timer starten","Date of birth":"Geburtsdatum","Start date":"Startdatum","End date":"Enddatum",Value:"Wert",Size:"Größe",Type:"Typ",Angle:"Winkel","How many?":"Wie viele?","Copy All":"Alles kopieren","Copy CSS":"CSS kopieren","🎲 Random":"🎲 Zufällig"},
tools:{
"keyboard-tester":["Tastaturtester","Teste jede Taste deiner Tastatur online."],
"mouse-tester":["Maustester & CPS-Test","Teste Maustasten, Scrollrad und Klickgeschwindigkeit."],
"mic-tester":["Mikrofontester","Teste dein Mikrofon und nimm deine Stimme auf."],
"webcam-tester":["Webcam-Tester","Teste deine Kamera online und mache ein Foto."],
"screen-test":["Pixelfehler- & Farbtest","Finde tote Pixel mit Vollbildfarben."],
"speaker-test":["Lautsprecher- & Kopfhörertest","Teste linken und rechten Kanal mit Tönen."],
"internet-speed-test":["Internet-Speed- & Ping-Test","Schneller Ping- und Download-Test."],
"typing-speed-test":["Tippgeschwindigkeitstest","Wörter pro Minute und Genauigkeit messen."],
"reaction-time-test":["Reaktionszeittest","Reaktionsgeschwindigkeit in Millisekunden."],
"spacebar-counter":["Leertasten-Zähler","Leertastenanschläge pro Sekunde zählen."],
"base64":["Base64 kodieren / dekodieren","Text zu Base64 kodieren oder dekodieren."],
"json-formatter":["JSON-Formatierer","JSON formatieren, verschönern und prüfen."],
"url-encode":["URL kodieren / dekodieren","URLs kodieren oder dekodieren."],
"password-generator":["Passwortgenerator","Starke Zufallspasswörter erstellen."],
"qr-code-generator":["QR-Code-Generator","QR-Codes erstellen, als PNG herunterladen."],
"word-counter":["Wort- & Zeichenzähler","Wörter, Zeichen, Sätze und Absätze zählen."],
"case-converter":["Groß-/Kleinschreibung","In GROSS, klein, Titel und mehr umwandeln."],
"lorem-ipsum":["Lorem-Ipsum-Generator","Platzhaltertext generieren."],
"color-picker":["Farbwähler & Konverter","Farben wählen, HEX/RGB/HSL umwandeln."],
"gradient-generator":["CSS-Verlaufsgenerator","Schöne Verläufe erstellen, Code kopieren."],
"hash-generator":["Hash-Generator (SHA-256)","SHA-1, SHA-256, SHA-384, SHA-512 Hashes."],
"uuid-generator":["UUID-Generator","UUID v4 sofort generieren."],
"timestamp-converter":["Zeitstempel-Konverter","Unix-Zeitstempel in Daten umwandeln."],
"markdown-preview":["Markdown-Vorschau","Markdown schreiben, HTML-Vorschau sehen."],
"html-entity":["HTML-Entity-Kodierer","Sonderzeichen in HTML-Entities kodieren."],
"loan-calculator":["Kreditrechner","Monatsrate, Gesamtzinsen und Gesamtzahlung."],
"discount-calculator":["Rabattrechner","Preis nach Rabatt und Ersparnis."],
"percentage-calculator":["Prozentrechner","Prozent, Erhöhung und Verringerung."],
"age-calculator":["Altersrechner","Genaues Alter ab Geburtsdatum."],
"bmi-calculator":["BMI-Rechner","Body-Mass-Index aus Größe und Gewicht."],
"unit-converter":["Einheitenkonverter","Länge, Gewicht und Temperatur."],
"currency-converter":["Währungskonverter","Mit eigenem Wechselkurs umrechnen."],
"date-difference":["Datumsdifferenz-Rechner","Wie viele Tage zwischen zwei Daten?"],
"stopwatch-timer":["Stoppuhr & Timer","Online-Stoppuhr mit Rundenzeiten und Countdown-Timer mit Alarm."],
"passport-photo":["Passfoto-Maker (35×45 mm)","Passfoto 35×45 mm erstellen und herunterladen."],
"image-compressor":["Bildkompressor","JPG/PNG ohne Upload komprimieren."],
"image-resizer":["Bildgrößen-Änderer","Bilder auf exakte Pixelgröße ändern."],
"image-to-pdf":["Bild zu PDF","JPG/PNG ohne Upload in PDF umwandeln."],
"pdf-tools":["PDF zusammenführen & teilen","PDFs zusammenführen oder Seiten extrahieren."],
"emoji-picker":["Emoji-Auswahl","Emojis auswählen und kopieren."],
"image-converter":["Bildformat-Konverter","Zwischen JPG, PNG und WebP umwandeln."]}};

/* ---- Portuguese ---- */
KT_I18N.pt={
ui:{all_tools:"Todas as ferramentas",about:"Sobre",home:"Início",privacy:"Privacidade",contact:"Contato",terms:"Termos",cookies:"Cookies",disclaimer:"Aviso legal",consent_text:"Usamos cookies para melhorar sua experiência e, se os anúncios estiverem ativados, mostrar publicidade relevante. Ao usar o Toolmint, você concorda com nossas políticas de",consent_and:"e",consent_policy:".",consent_ok:"Entendi",
footer_text:"ferramentas gratuitas que funcionam no seu navegador. Seus arquivos e textos nunca saem do seu dispositivo.",
made:"Feito para todos",pill:"{n} ferramentas grátis · Sem cadastro · 100% privado",
hero1:"Ferramentas gratuitas,",hero2:"simplesmente lindas.",
hero_p:"Testadores de teclado e microfone, calculadoras, ferramentas de imagem e PDF e utilitários para desenvolvedores — tudo grátis, no seu navegador. Seus arquivos nunca são enviados.",
search_ph:"🔍 Pesquisar ferramentas… (ex. teclado, PDF, empréstimo)",
why:"Por que Toolmint?",why1t:"Privado por design",why1p:"Tudo funciona no seu dispositivo. Fotos, PDFs e textos nunca saem do seu celular ou computador.",
why2t:"Rápido e grátis",why2p:"Sem cadastro, sem espera, sem pagamento. Abra uma ferramenta e use em segundos.",
why3t:"Para todos, no mundo todo",why3p:"Testadores, calculadoras e ferramentas de imagem/PDF para qualquer celular ou computador.",
related:"Ferramentas relacionadas",faq_how:"Como usar {name}",
faq_how_p:"Abra esta página, use a ferramenta acima e veja o resultado na hora. Sem cadastro nem instalação.",
faq_free:"É grátis e privado?",
faq_free_p:"Sim. {name} é totalmente grátis e funciona 100% no seu navegador. Nada é enviado para um servidor.",
faq_phone:"Funciona no meu celular?",
faq_phone_p:"Sim, esta ferramenta funciona em Android, iPhone, tablets e computadores.",
search_btn:"Pesquisar",palette_ph:"Pesquisar 41 ferramentas…",palette_hint:"↑↓ para navegar · Enter para abrir",popular:"Populares",trust_noup:"Sem uploads",trust_instant:"Resultados instantâneos",trust_offline:"Funciona offline",stat_lang:"8 idiomas",badge_free:"Grátis para sempre",badge_private:"100% privado — sem uploads",badge_nosignup:"Sem cadastro",foot_cats:"Categorias",foot_popular:"Ferramentas populares",foot_company:"Empresa",catdesc_testers:"Teste seu teclado, mouse, microfone, câmera, tela e alto-falantes em segundos.",catdesc_dev:"Codifique, formate, gere e converta: os utilitários diários dos desenvolvedores.",catdesc_calc:"Empréstimos, descontos, idade, IMC e mais, calculado na hora enquanto digita.",catdesc_img:"Comprima, redimensione e converta imagens e PDFs, sem enviar nada.",install:"Instalar app"},
cats:{"Testers":"Testadores","Developer & Text":"Desenvolvedores e texto","Calculators":"Calculadoras","Images & Documents":"Imagens e documentos"},
common:{Copy:"Copiar",Clear:"Limpar",Reset:"Redefinir",Calculate:"Calcular",Generate:"Gerar",Convert:"Converter",Stop:"Parar",Encode:"Codificar",Decode:"Decodificar",Result:"Resultado",Text:"Texto","Choose image":"Escolher imagem",Amount:"Valor",From:"De",To:"Para","Copy Result":"Copiar resultado","Copy Text":"Copiar texto","Download PNG":"Baixar PNG","Generate QR":"Gerar QR",Format:"Formato",Preview:"Pré-visualizar",Now:"Agora","Start Test":"Iniciar teste","Start Camera":"Iniciar câmera","Start Microphone":"Iniciar microfone","Take Snapshot":"Tirar foto","New Text":"Novo texto","Your text":"Seu texto","Choose photo":"Escolher foto","Choose images":"Escolher imagens","Make PDF":"Criar PDF","Merge PDFs":"Juntar PDFs","Extract Pages":"Extrair páginas","Copy Emojis":"Copiar emojis","Your emojis":"Seus emojis","⌫ Backspace":"⌫ Apagar","Convert & Download":"Converter e baixar","Compress & Download":"Comprimir e baixar","Resize & Download":"Redimensionar e baixar","Calculate Age":"Calcular idade","Calculate BMI":"Calcular IMC",Start:"Iniciar",Pause:"Pausar",Lap:"Volta","Start Timer":"Iniciar temporizador","Date of birth":"Data de nascimento","Start date":"Data inicial","End date":"Data final",Value:"Valor",Size:"Tamanho",Type:"Tipo",Angle:"Ângulo","How many?":"Quantos?","Copy All":"Copiar tudo","Copy CSS":"Copiar CSS","🎲 Random":"🎲 Aleatório"},
tools:{
"keyboard-tester":["Testador de teclado","Teste cada tecla do seu teclado online."],
"mouse-tester":["Testador de mouse e CPS","Teste botões, rolagem e velocidade de clique."],
"mic-tester":["Testador de microfone","Teste seu microfone e grave sua voz."],
"webcam-tester":["Testador de webcam","Teste sua câmera online e tire uma foto."],
"screen-test":["Teste de pixels e cor","Encontre pixels mortos com cores em tela cheia."],
"speaker-test":["Teste de alto-falantes","Teste canais esquerdo e direito com tons."],
"internet-speed-test":["Teste de velocidade e ping","Teste rápido de ping e download."],
"typing-speed-test":["Teste de velocidade de digitação","Palavras por minuto e precisão."],
"reaction-time-test":["Teste de tempo de reação","Velocidade de reação em milissegundos."],
"spacebar-counter":["Contador de barra de espaço","Conte pressionamentos por segundo."],
"base64":["Base64 codificar / decodificar","Codifique texto em Base64 ou decodifique."],
"json-formatter":["Formatador JSON","Formate, embeleze e valide JSON."],
"url-encode":["URL codificar / decodificar","Codifique ou decodifique URLs."],
"password-generator":["Gerador de senhas","Crie senhas fortes e aleatórias."],
"qr-code-generator":["Gerador de QR Code","Crie QR codes e baixe em PNG."],
"word-counter":["Contador de palavras","Conte palavras, caracteres e parágrafos."],
"case-converter":["Conversor de maiúsculas","MAIÚSCULAS, minúsculas, Título e mais."],
"lorem-ipsum":["Gerador Lorem Ipsum","Gere texto de preenchimento."],
"color-picker":["Seletor de cor","Escolha cores, converta HEX, RGB, HSL."],
"gradient-generator":["Gerador de gradientes CSS","Crie gradientes lindos e copie o código."],
"hash-generator":["Gerador de hash (SHA-256)","Hashes SHA-1, SHA-256, SHA-384, SHA-512."],
"uuid-generator":["Gerador UUID","Gere UUID v4 na hora."],
"timestamp-converter":["Conversor de timestamp","Converta timestamps Unix em datas."],
"markdown-preview":["Pré-visualização Markdown","Escreva Markdown e veja o HTML."],
"html-entity":["Codificador de entidades HTML","Codifique caracteres especiais."],
"loan-calculator":["Calculadora de empréstimo","Parcela mensal, juros e total."],
"discount-calculator":["Calculadora de desconto","Preço com desconto e economia."],
"percentage-calculator":["Calculadora de porcentagem","Porcentagem, aumento e redução."],
"age-calculator":["Calculadora de idade","Idade exata pela data de nascimento."],
"bmi-calculator":["Calculadora de IMC","Índice de massa corporal."],
"unit-converter":["Conversor de unidades","Comprimento, peso e temperatura."],
"currency-converter":["Conversor de moeda","Converta com sua própria taxa."],
"date-difference":["Diferença entre datas","Quantos dias entre duas datas?"],
"stopwatch-timer":["Cronômetro e temporizador","Cronômetro online com voltas e temporizador com alarme."],
"passport-photo":["Foto de passaporte (35×45 mm)","Crie foto 35×45 mm e baixe."],
"image-compressor":["Compressor de imagens","Comprima JPG/PNG sem enviar."],
"image-resizer":["Redimensionador de imagens","Redimensione em pixels exatos."],
"image-to-pdf":["Imagem para PDF","Converta JPG/PNG em PDF sem enviar."],
"pdf-tools":["Juntar e dividir PDF","Junte PDFs ou extraia páginas."],
"emoji-picker":["Seletor de emojis","Escolha e copie emojis."],
"image-converter":["Conversor de formato de imagem","Converta entre JPG, PNG e WebP."]}};

/* ---- Hindi ---- */
KT_I18N.hi={
ui:{all_tools:"सभी टूल",about:"हमारे बारे में",home:"होम",privacy:"गोपनीयता",contact:"संपर्क",terms:"शर्तें",cookies:"कुकीज़",disclaimer:"अस्वीकरण",consent_text:"हम आपके अनुभव को बेहतर बनाने और, यदि विज्ञापन सक्षम हैं, प्रासंगिक विज्ञापन दिखाने के लिए कुकीज़ का उपयोग करते हैं। Toolmint का उपयोग करके आप हमारी नीतियों से सहमत होते हैं:",consent_and:"और",consent_policy:"।",consent_ok:"समझ गया",
footer_text:"मुफ़्त ऑनलाइन टूल जो आपके ब्राउज़र में चलते हैं। आपकी फ़ाइलें और टेक्स्ट कभी आपके डिवाइस से बाहर नहीं जाते।",
made:"सभी के लिए बनाया गया",pill:"{n} मुफ़्त टूल · कोई साइन-अप नहीं · 100% निजी",
hero1:"मुफ़्त ऑनलाइन टूल,",hero2:"बेहद सरल और सुंदर।",
hero_p:"कीबोर्ड व माइक टेस्ट, कैलकुलेटर, इमेज व PDF टूल और डेवलपर यूटिलिटी — सब मुफ़्त, आपके ब्राउज़र में। आपकी फ़ाइलें कभी अपलोड नहीं होतीं।",
search_ph:"🔍 टूल खोजें… (जैसे कीबोर्ड, PDF, लोन)",
why:"Toolmint क्यों?",why1t:"डिज़ाइन से निजी",why1p:"सब कुछ आपके डिवाइस पर चलता है। फ़ोटो, PDF और टेक्स्ट कभी आपके फ़ोन या कंप्यूटर से बाहर नहीं जाते।",
why2t:"तेज़ और मुफ़्त",why2p:"कोई साइन-अप नहीं, कोई इंतज़ार नहीं, कोई भुगतान नहीं। टूल खोलें और सेकंडों में उपयोग करें।",
why3t:"सबके लिए, पूरी दुनिया में",why3p:"टेस्टर, कैलकुलेटर और इमेज/PDF टूल जो किसी भी फ़ोन या कंप्यूटर पर चलते हैं।",
related:"संबंधित टूल",faq_how:"{name} का उपयोग कैसे करें",
faq_how_p:"यह पेज खोलें, ऊपर दिया टूल उपयोग करें और तुरंत परिणाम पाएँ। कोई साइन-अप या इंस्टॉल नहीं।",
faq_free:"क्या यह मुफ़्त और निजी है?",
faq_free_p:"हाँ। {name} पूरी तरह मुफ़्त है और 100% आपके ब्राउज़र में चलता है। कुछ भी सर्वर पर अपलोड नहीं होता।",
faq_phone:"क्या यह मेरे फ़ोन पर चलेगा?",
faq_phone_p:"हाँ, यह टूल Android, iPhone, टैबलेट और कंप्यूटर पर चलता है।",
search_btn:"खोजें",palette_ph:"41 टूल खोजें…",palette_hint:"↑↓ नेविगेट करें · खोलने के लिए Enter",popular:"लोकप्रिय",trust_noup:"कोई अपलोड नहीं",trust_instant:"तुरंत परिणाम",trust_offline:"ऑफ़लाइन काम करता है",stat_lang:"8 भाषाएँ",badge_free:"हमेशा मुफ़्त",badge_private:"100% निजी — कोई अपलोड नहीं",badge_nosignup:"साइन-अप नहीं",foot_cats:"श्रेणियाँ",foot_popular:"लोकप्रिय टूल",foot_company:"कंपनी",catdesc_testers:"अपना कीबोर्ड, माउस, माइक, कैमरा, स्क्रीन और स्पीकर सेकंडों में जांचें।",catdesc_dev:"एन्कोड, फ़ॉर्मेट, जनरेट और कन्वर्ट करें — डेवलपर्स के रोज़ के उपयोगी टूल।",catdesc_calc:"लोन, डिस्काउंट, उम्र, BMI और बहुत कुछ, टाइप करते ही तुरंत गणना।",catdesc_img:"छवियाँ और PDF कंप्रेस, रीसाइज़ और कन्वर्ट करें — बिना कुछ अपलोड किए।",install:"ऐप इंस्टॉल करें"},
cats:{"Testers":"टेस्टर","Developer & Text":"डेवलपर और टेक्स्ट","Calculators":"कैलकुलेटर","Images & Documents":"इमेज और दस्तावेज़"},
common:{Copy:"कॉपी",Clear:"साफ़ करें",Reset:"रीसेट",Calculate:"गणना करें",Generate:"बनाएँ",Convert:"बदलें",Stop:"रोकें",Encode:"एनकोड",Decode:"डीकोड",Result:"परिणाम",Text:"टेक्स्ट","Choose image":"इमेज चुनें",Amount:"राशि",From:"से",To:"तक","Copy Result":"परिणाम कॉपी करें","Copy Text":"टेक्स्ट कॉपी करें","Download PNG":"PNG डाउनलोड करें","Generate QR":"QR बनाएँ",Format:"फ़ॉर्मेट",Preview:"झलक",Now:"अभी","Start Test":"टेस्ट शुरू करें","Start Camera":"कैमरा शुरू करें","Start Microphone":"माइक शुरू करें","Take Snapshot":"फ़ोटो लें","New Text":"नया टेक्स्ट","Your text":"आपका टेक्स्ट","Choose photo":"फ़ोटो चुनें","Choose images":"इमेज चुनें","Make PDF":"PDF बनाएँ","Merge PDFs":"PDF जोड़ें","Extract Pages":"पेज निकालें","Copy Emojis":"इमोजी कॉपी करें","Your emojis":"आपके इमोजी","⌫ Backspace":"⌫ मिटाएँ","Convert & Download":"बदलें और डाउनलोड करें","Compress & Download":"कंप्रेस और डाउनलोड करें","Resize & Download":"आकार बदलें और डाउनलोड करें","Calculate Age":"उम्र निकालें","Calculate BMI":"BMI निकालें",Start:"शुरू करें",Pause:"विराम",Lap:"लैप","Start Timer":"टाइमर शुरू करें","Date of birth":"जन्म तिथि","Start date":"शुरू तिथि","End date":"अंतिम तिथि",Value:"मान",Size:"आकार",Type:"प्रकार",Angle:"कोण","How many?":"कितने?","Copy All":"सब कॉपी करें","Copy CSS":"CSS कॉपी करें","🎲 Random":"🎲 यादृच्छिक"},
tools:{
"keyboard-tester":["कीबोर्ड टेस्टर","अपने कीबोर्ड की हर कुंजी ऑनलाइन टेस्ट करें।"],
"mouse-tester":["माउस टेस्टर और CPS","माउस बटन, स्क्रॉल और क्लिक गति टेस्ट करें।"],
"mic-tester":["माइक्रोफ़ोन टेस्टर","अपना माइक टेस्ट करें और आवाज़ रिकॉर्ड करें।"],
"webcam-tester":["वेबकैम टेस्टर","अपना कैमरा ऑनलाइन टेस्ट करें और फ़ोटो लें।"],
"screen-test":["डेड पिक्सेल और रंग टेस्ट","फ़ुल-स्क्रीन रंगों से डेड पिक्सेल खोजें।"],
"speaker-test":["स्पीकर और हेडफ़ोन टेस्ट","टोन से बाएँ-दाएँ चैनल टेस्ट करें।"],
"internet-speed-test":["इंटरनेट स्पीड और पिंग टेस्ट","तेज़ पिंग और डाउनलोड गति टेस्ट।"],
"typing-speed-test":["टाइपिंग गति टेस्ट","शब्द प्रति मिनट और सटीकता मापें।"],
"reaction-time-test":["प्रतिक्रिया समय टेस्ट","मिलीसेकंड में प्रतिक्रिया गति मापें।"],
"spacebar-counter":["स्पेसबार काउंटर","प्रति सेकंड स्पेसबार दबाव गिनें।"],
"base64":["Base64 एनकोड / डीकोड","टेक्स्ट को Base64 में बदलें या वापस लाएँ।"],
"json-formatter":["JSON फ़ॉर्मेटर","JSON फ़ॉर्मेट, सुंदर और सत्यापित करें।"],
"url-encode":["URL एनकोड / डीकोड","URL एनकोड या डीकोड करें।"],
"password-generator":["पासवर्ड जनरेटर","मज़बूत यादृच्छिक पासवर्ड बनाएँ।"],
"qr-code-generator":["QR कोड जनरेटर","QR कोड बनाएँ, PNG डाउनलोड करें।"],
"word-counter":["शब्द और अक्षर काउंटर","शब्द, अक्षर, वाक्य और पैराग्राफ़ गिनें।"],
"case-converter":["केस कनवर्टर","बड़े, छोटे, टाइटल केस में बदलें।"],
"lorem-ipsum":["Lorem Ipsum जनरेटर","प्लेसहोल्डर टेक्स्ट बनाएँ।"],
"color-picker":["कलर पिकर","रंग चुनें, HEX/RGB/HSL बदलें।"],
"gradient-generator":["CSS ग्रेडिएंट जनरेटर","सुंदर ग्रेडिएंट बनाएँ, कोड कॉपी करें।"],
"hash-generator":["हैश जनरेटर (SHA-256)","SHA-1, SHA-256, SHA-384, SHA-512 हैश।"],
"uuid-generator":["UUID जनरेटर","UUID v4 तुरंत बनाएँ।"],
"timestamp-converter":["टाइमस्टैम्प कनवर्टर","Unix टाइमस्टैम्प को तिथि में बदलें।"],
"markdown-preview":["Markdown झलक","Markdown लिखें, HTML झलक देखें।"],
"html-entity":["HTML एंटिटी एनकोडर","विशेष अक्षर HTML एंटिटी में बदलें।"],
"loan-calculator":["लोन कैलकुलेटर","मासिक किस्त, कुल ब्याज और कुल भुगतान।"],
"discount-calculator":["डिस्काउंट कैलकुलेटर","छूट के बाद कीमत और बचत।"],
"percentage-calculator":["प्रतिशत कैलकुलेटर","प्रतिशत, वृद्धि और कमी।"],
"age-calculator":["उम्र कैलकुलेटर","जन्म तिथि से सटीक उम्र।"],
"bmi-calculator":["BMI कैलकुलेटर","ऊँचाई और वज़न से बॉडी मास इंडेक्स।"],
"unit-converter":["इकाई कनवर्टर","लंबाई, वज़न और तापमान।"],
"currency-converter":["मुद्रा कनवर्टर","अपनी विनिमय दर से बदलें।"],
"date-difference":["तिथि अंतर कैलकुलेटर","दो तिथियों के बीच कितने दिन?"],
"stopwatch-timer":["स्टॉपवॉच और टाइमर","लैप समय के साथ ऑनलाइन स्टॉपवॉच और अलार्म वाला काउंटडाउन टाइमर।"],
"passport-photo":["पासपोर्ट फ़ोटो (35×45 mm)","35×45 mm फ़ोटो बनाएँ और डाउनलोड करें।"],
"image-compressor":["इमेज कंप्रेसर","बिना अपलोड JPG/PNG कंप्रेस करें।"],
"image-resizer":["इमेज आकार बदलें","सटीक पिक्सेल आकार में बदलें।"],
"image-to-pdf":["इमेज से PDF","बिना अपलोड JPG/PNG को PDF बनाएँ।"],
"pdf-tools":["PDF जोड़ें और बाँटें","PDF जोड़ें या पेज निकालें।"],
"emoji-picker":["इमोजी पिकर","इमोजी चुनें और कॉपी करें।"],
"image-converter":["इमेज फ़ॉर्मेट कनवर्टर","JPG, PNG और WebP में बदलें।"]}};

/* ---- Arabic (RTL) ---- */
KT_I18N.ar={
ui:{all_tools:"كل الأدوات",about:"حول",home:"الرئيسية",privacy:"الخصوصية",contact:"اتصل بنا",terms:"الشروط",cookies:"ملفات تعريف الارتباط",disclaimer:"إخلاء المسؤولية",consent_text:"نستخدم ملفات تعريف الارتباط لتحسين تجربتك، وإذا كانت الإعلانات مفعّلة، لعرض إعلانات ذات صلة. باستخدامك Toolmint فأنت توافق على سياساتنا:",consent_and:"و",consent_policy:".",consent_ok:"حسنًا",
footer_text:"أدوات مجانية تعمل في متصفحك. ملفاتك ونصوصك لا تغادر جهازك أبدًا.",
made:"صُنع للجميع",pill:"{n} أداة مجانية · بدون تسجيل · خصوصية 100%",
hero1:"أدوات مجانية عبر الإنترنت،",hero2:"بسيطة وجميلة.",
hero_p:"أدوات اختبار لوحة المفاتيح والميكروفون، حاسبات، أدوات صور وPDF وأدوات للمطورين — كلها مجانية في متصفحك. ملفاتك لا تُرفع أبدًا.",
search_ph:"🔍 ابحث عن أداة… (مثل لوحة مفاتيح، PDF، قرض)",
why:"لماذا Toolmint؟",why1t:"خصوصية بالتصميم",why1p:"كل شيء يعمل على جهازك. الصور وPDF والنصوص لا تغادر هاتفك أو حاسوبك أبدًا.",
why2t:"سريع ومجاني",why2p:"بدون تسجيل وبدون انتظار وبدون دفع. افتح أداة واستخدمها في ثوانٍ.",
why3t:"للجميع، في كل العالم",why3p:"أدوات اختبار وحاسبات وأدوات صور وPDF تعمل على أي هاتف أو حاسوب.",
related:"أدوات ذات صلة",faq_how:"كيفية استخدام {name}",
faq_how_p:"افتح هذه الصفحة، استخدم الأداة أعلاه واحصل على النتيجة فورًا. بدون تسجيل أو تثبيت.",
faq_free:"هل هو مجاني وخاص؟",
faq_free_p:"نعم. {name} مجاني تمامًا ويعمل 100% في متصفحك. لا شيء يُرفع إلى خادم.",
faq_phone:"هل يعمل على هاتفي؟",
faq_phone_p:"نعم، هذه الأداة تعمل على Android وiPhone والأجهزة اللوحية والحواسيب.",
search_btn:"بحث",palette_ph:"ابحث في 41 أداة…",palette_hint:"↑↓ للتنقل · Enter للفتح",popular:"الأكثر استخدامًا",trust_noup:"بدون رفع ملفات",trust_instant:"نتائج فورية",trust_offline:"يعمل دون اتصال",stat_lang:"8 لغات",badge_free:"مجاني دائمًا",badge_private:"خصوصية 100% — بدون رفع",badge_nosignup:"بدون تسجيل",foot_cats:"الفئات",foot_popular:"أدوات شائعة",foot_company:"الشركة",catdesc_testers:"اختبر لوحة المفاتيح والفأرة والميكروفون والكاميرا والشاشة والسماعات في ثوانٍ.",catdesc_dev:"ترميز وتنسيق وإنشاء وتحويل — الأدوات اليومية للمطورين.",catdesc_calc:"القروض والخصومات والعمر ومؤشر كتلة الجسم والمزيد، تُحسب فورًا أثناء الكتابة.",catdesc_img:"اضغط الصور وملفات PDF وغيّر حجمها وحوّلها — دون رفع أي شيء.",install:"تثبيت التطبيق"},
cats:{"Testers":"أدوات الاختبار","Developer & Text":"المطورون والنصوص","Calculators":"الحاسبات","Images & Documents":"الصور والمستندات"},
common:{Copy:"نسخ",Clear:"مسح",Reset:"إعادة تعيين",Calculate:"احسب",Generate:"إنشاء",Convert:"تحويل",Stop:"إيقاف",Encode:"تشفير",Decode:"فك التشفير",Result:"النتيجة",Text:"النص","Choose image":"اختر صورة",Amount:"المبلغ",From:"من",To:"إلى","Copy Result":"نسخ النتيجة","Copy Text":"نسخ النص","Download PNG":"تنزيل PNG","Generate QR":"إنشاء QR",Format:"التنسيق",Preview:"معاينة",Now:"الآن","Start Test":"بدء الاختبار","Start Camera":"بدء الكاميرا","Start Microphone":"بدء الميكروفون","Take Snapshot":"التقاط صورة","New Text":"نص جديد","Your text":"نصك","Choose photo":"اختر صورة","Choose images":"اختر صورًا","Make PDF":"إنشاء PDF","Merge PDFs":"دمج PDF","Extract Pages":"استخراج الصفحات","Copy Emojis":"نسخ الإيموجي","Your emojis":"إيموجياتك","⌫ Backspace":"⌫ حذف","Convert & Download":"تحويل وتنزيل","Compress & Download":"ضغط وتنزيل","Resize & Download":"تغيير الحجم وتنزيل","Calculate Age":"حساب العمر","Calculate BMI":"حساب BMI",Start:"بدء",Pause:"إيقاف مؤقت",Lap:"لفة","Start Timer":"بدء المؤقّت","Date of birth":"تاريخ الميلاد","Start date":"تاريخ البدء","End date":"تاريخ الانتهاء",Value:"القيمة",Size:"الحجم",Type:"النوع",Angle:"الزاوية","How many?":"كم؟","Copy All":"نسخ الكل","Copy CSS":"نسخ CSS","🎲 Random":"🎲 عشوائي"},
tools:{
"keyboard-tester":["اختبار لوحة المفاتيح","اختبر كل مفتاح في لوحة مفاتيحك عبر الإنترنت."],
"mouse-tester":["اختبار الفأرة وCPS","اختبر أزرار الفأرة والتمرير وسرعة النقر."],
"mic-tester":["اختبار الميكروفون","اختبر ميكروفونك وسجّل صوتك."],
"webcam-tester":["اختبار كاميرا الويب","اختبر كاميرتك عبر الإنترنت والتقط صورة."],
"screen-test":["اختبار البكسلات الميتة والألوان","ابحث عن البكسلات الميتة بألوان ملء الشاشة."],
"speaker-test":["اختبار السماعات","اختبر القناتين اليسرى واليمنى بالنغمات."],
"internet-speed-test":["اختبار سرعة الإنترنت والبينغ","اختبار سريع للبينغ وسرعة التنزيل."],
"typing-speed-test":["اختبار سرعة الكتابة","قس الكلمات في الدقيقة والدقة."],
"reaction-time-test":["اختبار زمن رد الفعل","قس سرعة رد فعلك بالميلي ثانية."],
"spacebar-counter":["عداد مسطرة المسافة","عدّ ضغطات مسطرة المسافة في الثانية."],
"base64":["Base64 تشفير / فك","شفّر النص إلى Base64 أو فكّه."],
"json-formatter":["منسّق JSON","نسّق وجمّل وتحقّق من JSON."],
"url-encode":["URL تشفير / فك","شفّر أو فكّ تشفير الروابط."],
"password-generator":["مولّد كلمات المرور","أنشئ كلمات مرور قوية وعشوائية."],
"qr-code-generator":["مولّد رموز QR","أنشئ رموز QR ونزّلها PNG."],
"word-counter":["عداد الكلمات","عدّ الكلمات والأحرف والجمل والفقرات."],
"case-converter":["محوّل حالة الأحرف","أحرف كبيرة وصغيرة وعنوان والمزيد."],
"lorem-ipsum":["مولّد Lorem Ipsum","أنشئ نصًا تجريبيًا."],
"color-picker":["منتقي الألوان","اختر الألوان وحوّل HEX وRGB وHSL."],
"gradient-generator":["مولّد تدرجات CSS","أنشئ تدرجات جميلة وانسخ الكود."],
"hash-generator":["مولّد الهاش (SHA-256)","هاش SHA-1 وSHA-256 وSHA-384 وSHA-512."],
"uuid-generator":["مولّد UUID","أنشئ UUID v4 فورًا."],
"timestamp-converter":["محوّل الطابع الزمني","حوّل طوابع Unix إلى تواريخ."],
"markdown-preview":["معاينة Markdown","اكتب Markdown وشاهد معاينة HTML."],
"html-entity":["مشفّر كيانات HTML","شفّر الأحرف الخاصة إلى كيانات HTML."],
"loan-calculator":["حاسبة القروض","القسط الشهري وإجمالي الفائدة والدفع."],
"discount-calculator":["حاسبة الخصم","السعر بعد الخصم ومقدار التوفير."],
"percentage-calculator":["حاسبة النسبة المئوية","النسبة والزيادة والنقصان."],
"age-calculator":["حاسبة العمر","العمر الدقيق من تاريخ الميلاد."],
"bmi-calculator":["حاسبة BMI","مؤشر كتلة الجسم من الطول والوزن."],
"unit-converter":["محوّل الوحدات","الطول والوزن ودرجة الحرارة."],
"currency-converter":["محوّل العملات","حوّل بسعر الصرف الخاص بك."],
"date-difference":["حاسبة الفرق بين التواريخ","كم يومًا بين تاريخين؟"],
"stopwatch-timer":["ساعة إيقاف ومؤقّت","ساعة إيقاف عبر الإنترنت مع أوقات اللفات ومؤقّت عدّ تنازلي مع منبّه."],
"passport-photo":["صورة جواز السفر (35×45 مم)","أنشئ صورة 35×45 مم ونزّلها."],
"image-compressor":["ضاغط الصور","اضغط JPG/PNG بدون رفع."],
"image-resizer":["مغيّر حجم الصور","غيّر الحجم ببكسلات دقيقة."],
"image-to-pdf":["صورة إلى PDF","حوّل JPG/PNG إلى PDF بدون رفع."],
"pdf-tools":["دمج وتقسيم PDF","ادمج PDF أو استخرج الصفحات."],
"emoji-picker":["منتقي الإيموجي","اختر الإيموجي وانسخها."],
"image-converter":["محوّل صيغة الصور","حوّل بين JPG وPNG وWebP."]}};

/* ---- Japanese ---- */
KT_I18N.ja={
ui:{all_tools:"すべてのツール",about:"概要",home:"ホーム",privacy:"プライバシー",contact:"お問い合わせ",terms:"利用規約",cookies:"Cookie",disclaimer:"免責事項",consent_text:"当サイトは、体験の向上と、広告が有効な場合に関連広告の表示のためにCookieを使用します。Toolmintを利用することで、当サイトのポリシーに同意したものとみなされます：",consent_and:"および",consent_policy:"。",consent_ok:"了解",
footer_text:"ブラウザで動く無料オンラインツール。ファイルやテキストがデバイスの外に出ることはありません。",
made:"みんなのために",pill:"無料ツール{n}個 · 登録不要 · 100%プライベート",
hero1:"無料オンラインツール、",hero2:"美しくシンプルに。",
hero_p:"キーボード・マイクテスト、計算機、画像・PDFツール、開発者向けユーティリティ — すべて無料、ブラウザで動作。ファイルはアップロードされません。",
search_ph:"🔍 ツールを検索…（例：キーボード、PDF、ローン）",
why:"Toolmintを選ぶ理由",why1t:"プライバシー設計",why1p:"すべてデバイス上で動作。写真・PDF・テキストがスマホやパソコンの外に出ません。",
why2t:"高速＆無料",why2p:"登録・待ち時間・支払いなし。開いて数秒で使えます。",
why3t:"世界中のみんなに",why3p:"どのスマホ・パソコンでも動くテスト、計算、画像・PDFツール。",
related:"関連ツール",faq_how:"{name}の使い方",
faq_how_p:"このページを開き、上のツールを使ってすぐに結果を得られます。登録もインストールも不要です。",
faq_free:"無料でプライベートですか？",
faq_free_p:"はい。{name}は完全無料で100%ブラウザで動作します。サーバーへのアップロードはありません。",
faq_phone:"スマホでも使えますか？",
faq_phone_p:"はい。Android、iPhone、タブレット、パソコンで使えます。",
search_btn:"検索",palette_ph:"41のツールを検索…",palette_hint:"↑↓で移動 · Enterで開く",popular:"人気",trust_noup:"アップロードなし",trust_instant:"即座に結果表示",trust_offline:"オフライン対応",stat_lang:"8言語",badge_free:"ずっと無料",badge_private:"100%プライベート — アップロードなし",badge_nosignup:"登録不要",foot_cats:"カテゴリー",foot_popular:"人気のツール",foot_company:"会社情報",catdesc_testers:"キーボード、マウス、マイク、カメラ、画面、スピーカーを数秒でテスト。",catdesc_dev:"エンコード、整形、生成、変換 — 開発者が毎日使うユーティリティ。",catdesc_calc:"ローン、割引、年齢、BMIなどを入力と同時に即計算。",catdesc_img:"画像やPDFを圧縮・リサイズ・変換 — アップロードは一切なし。",install:"アプリをインストール"},
cats:{"Testers":"テスト","Developer & Text":"開発者＆テキスト","Calculators":"計算機","Images & Documents":"画像＆ドキュメント"},
common:{Copy:"コピー",Clear:"クリア",Reset:"リセット",Calculate:"計算",Generate:"生成",Convert:"変換",Stop:"停止",Encode:"エンコード",Decode:"デコード",Result:"結果",Text:"テキスト","Choose image":"画像を選択",Amount:"金額",From:"から",To:"へ","Copy Result":"結果をコピー","Copy Text":"テキストをコピー","Download PNG":"PNGをダウンロード","Generate QR":"QRを生成",Format:"形式",Preview:"プレビュー",Now:"今","Start Test":"テスト開始","Start Camera":"カメラ開始","Start Microphone":"マイク開始","Take Snapshot":"写真を撮る","New Text":"新しいテキスト","Your text":"あなたのテキスト","Choose photo":"写真を選択","Choose images":"画像を選択","Make PDF":"PDFを作成","Merge PDFs":"PDFを結合","Extract Pages":"ページを抽出","Copy Emojis":"絵文字をコピー","Your emojis":"あなたの絵文字","⌫ Backspace":"⌫ 削除","Convert & Download":"変換してダウンロード","Compress & Download":"圧縮してダウンロード","Resize & Download":"リサイズしてダウンロード","Calculate Age":"年齢を計算","Calculate BMI":"BMIを計算",Start:"スタート",Pause:"一時停止",Lap:"ラップ","Start Timer":"タイマー開始","Date of birth":"生年月日","Start date":"開始日","End date":"終了日",Value:"値",Size:"サイズ",Type:"種類",Angle:"角度","How many?":"いくつ？","Copy All":"すべてコピー","Copy CSS":"CSSをコピー","🎲 Random":"🎲 ランダム"},
tools:{
"keyboard-tester":["キーボードテスト","キーボードの全キーをオンラインでテスト。"],
"mouse-tester":["マウステスト＆CPS","ボタン、スクロール、クリック速度をテスト。"],
"mic-tester":["マイクテスト","マイクをテストし、声を録音再生。"],
"webcam-tester":["ウェブカメラテスト","カメラをテストし、写真を撮影。"],
"screen-test":["ドット抜け＆カラーテスト","全画面カラーでドット抜けを確認。"],
"speaker-test":["スピーカー＆ヘッドホンテスト","左右チャンネルをトーンでテスト。"],
"internet-speed-test":["ネット速度＆Pingテスト","Pingとダウンロード速度を素早くテスト。"],
"typing-speed-test":["タイピング速度テスト","1分あたりの単語数と正確さを測定。"],
"reaction-time-test":["反応時間テスト","反応速度をミリ秒で測定。"],
"spacebar-counter":["スペースバーカウンター","1秒あたりのスペースキー回数を数える。"],
"base64":["Base64エンコード/デコード","テキストをBase64に変換、または復元。"],
"json-formatter":["JSONフォーマッター","JSONを整形・圧縮・検証。"],
"url-encode":["URLエンコード/デコード","URLをエンコードまたはデコード。"],
"password-generator":["パスワード生成","強力なランダムパスワードを生成。"],
"qr-code-generator":["QRコード生成","QRコードを作成しPNGで保存。"],
"word-counter":["単語・文字カウンター","単語、文字、文、段落を数える。"],
"case-converter":["大文字小文字変換","大文字、小文字、タイトルケースなど。"],
"lorem-ipsum":["Lorem Ipsum生成","ダミーテキストを生成。"],
"color-picker":["カラーピッカー","色を選びHEX/RGB/HSLを変換。"],
"gradient-generator":["CSSグラデーション生成","美しいグラデーションを作成しコードをコピー。"],
"hash-generator":["ハッシュ生成（SHA-256）","SHA-1、SHA-256、SHA-384、SHA-512。"],
"uuid-generator":["UUID生成","UUID v4をすぐに生成。"],
"timestamp-converter":["タイムスタンプ変換","Unixタイムスタンプと日付を変換。"],
"markdown-preview":["Markdownプレビュー","Markdownを書きHTMLプレビュー表示。"],
"html-entity":["HTMLエンティティ変換","特殊文字をHTMLエンティティに変換。"],
"loan-calculator":["ローン計算機","月々の返済額、利息総額、支払総額。"],
"discount-calculator":["割引計算機","割引後の価格と節約額。"],
"percentage-calculator":["パーセント計算機","割合、増加、減少を計算。"],
"age-calculator":["年齢計算機","生年月日から正確な年齢を計算。"],
"bmi-calculator":["BMI計算機","身長と体重からBMIを計算。"],
"unit-converter":["単位変換","長さ、重さ、温度を変換。"],
"currency-converter":["通貨変換","自分の為替レートで変換。"],
"date-difference":["日付の差計算機","2つの日付の間の日数は？"],
"stopwatch-timer":["ストップウォッチ＆タイマー","ラップタイム付きオンラインストップウォッチとアラーム付きカウントダウンタイマー。"],
"passport-photo":["パスポート写真（35×45mm）","35×45mm写真を作成して保存。"],
"image-compressor":["画像圧縮","アップロードなしでJPG/PNGを圧縮。"],
"image-resizer":["画像リサイズ","正確なピクセルサイズに変更。"],
"image-to-pdf":["画像からPDF","アップロードなしでJPG/PNGをPDF化。"],
"pdf-tools":["PDF結合＆分割","PDFを結合、またはページを抽出。"],
"emoji-picker":["絵文字ピッカー","絵文字を選んでコピー。"],
"image-converter":["画像形式変換","JPG、PNG、WebPを相互変換。"]}};
