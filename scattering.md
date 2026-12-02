# Der freie Ebenendetektor und sein auslaufender Streukanal

Für einen Detektor in der Ebene \(z=L\) bestimmt die auslaufende Verteilung des **normalen** Impulses, welche Wahrscheinlichkeit in einem fernen Zeitfenster ankommt. Wir zeigen dies getrennt für das ABK-Maß und für den physikalischen Strom. Der Beweis über Zeitfenster benötigt eine auslaufende Asymptote in der Hilbertraumnorm. Für eine konkrete Klasse glatter Potentiale erhalten wir zusätzlich die führende **Zeitdichte**. Der Transport eines ABK-Maßes mit einem Wellenoperator wurde bereits in einer Dimension untersucht. [Baute, Egusquiza und Muga, Abschnitt II.C, Gleichungen 18–21](https://arxiv.org/pdf/quant-ph/0102005)

## 1. Freies Maß, Normierung und Zeitverschiebung

Wir arbeiten auf \(\mathbb R^3\) mit \(H_0=P^2/(2m)\), \(U_0(t)=e^{-itH_0/\hbar}\). Die Präparationszeit ist vorerst null. In der unitär normierten Impulsdarstellung sei \(f(p)=\widehat\phi(\,\cdot\,,p)\in\mathcal K=L^2(\mathbb R^2,d^2p_\perp)\) die Wellenfunktion beim vorzeichenbehafteten Normalimpuls \(p=p_z\). Die Impulsprojektionen \(D_\sigma=\mathbf1_{\{\sigma P_z>0\}}\) für \(\sigma=\pm1\) ergänzen sich zur Identität, da \(P_z\) keine Eigenmasse bei null hat.

Für beide Richtungen definiert man zunächst auf glatten Impulspaketen

\[
 (K_L f)_\sigma(t)=\frac{1}{\sqrt{2\pi\hbar}}\int_0^\infty
 \sqrt{\frac{u}{m}}\,
 e^{i\sigma u L/\hbar-it u^2/(2m\hbar)} f(\sigma u)\,du .
\]

Die transversale freie Zeitentwicklung ist ein gemeinsamer unitärer Faktor in \(\mathcal K\) und entfällt in der Ebenenwahrscheinlichkeit. Die Dichte ist \(\Pi_L(t)=\sum_\sigma\|(K_L f)_\sigma(t)\|_{\mathcal K}^2\). Dies ist die freie ABK-Verteilung für die gesamte Ebene. [Das und Nöth, Abschnitt II.A](https://arxiv.org/pdf/2102.02661)

Zum Normierungsbeweis substituiere \(e=u^2/(2m)\). Das transformierte Integrandengewicht ist
\(g_\sigma(e)=\sqrt{m/u}\,e^{i\sigma uL/\hbar}f(\sigma u)\) für \(e>0\), mit Nullfortsetzung für \(e<0\). Dann ist \((K_L f)_\sigma\) die Fouriertransformierte von \(g_\sigma\). Plancherel liefert

\[
 \int_\mathbb R\!\|(K_L f)_\sigma(t)\|^2dt
 =\int_0^\infty\!\|g_\sigma(e)\|^2de
 =\int_0^\infty\!\|f(\sigma u)\|^2du .
\]

Somit setzt sich \(K_L\) als Isometrie auf den gesamten Hilbertraum fort. Für eine Borelmenge \(B\subset\mathbb R\) ist \(E_L^0(B)=K_L^*\mathbf1_B K_L\) positiv, abzählbar additiv im schwachen Operatorsinn und \(E_L^0(\mathbb R)=I\). Die zusätzliche freie Masse bei \(\infty\) ist null. Unter \(U_0(h)\) wird \(K_Lf(t)\) bis auf die gemeinsame transversale Unitäre zu \(K_Lf(t+h)\). Daher gilt

\[
 U_0(h)^*E_L^0(B)U_0(h)=E_L^0(B+h).
\]

Das Maß lebt auf der ganzen Zeitachse. Beispielsweise erscheinen bei positivem \(L\) auslaufende negative Normalgeschwindigkeiten in der ballistischen Skalierung bei negativen Zeiten.

## 2. Zwei Beweise desselben Fernfeldgrenzwerts

Im Folgenden wächst \(L>0\) gegen unendlich. Fixiere \(0<a<b<\infty\) und das Zeitfenster \([aL,bL]\). Schreibe \(g(p)=\|f(p)\|_{\mathcal K}^2\). Dann gilt

\[
 \lim_{L\to\infty}\langle\phi,E_L^0([aL,bL])\phi\rangle
 =\int_{m/b}^{m/a}g(p)\,dp. \tag{1}
\]

**ABK-Seite.** Für eine glatte kompakt getragene Impulsfunktion, deren Träger \(p_z=0\) meidet, hat die Phase \(p-sp^2/(2m)\) bei \(t=sL\) den kritischen Punkt \(p_*=m/s>0\). Der negative Zweig liefert durch partielle Integration \(O_N(L^{-N})\) für jedes \(N\). Im positiven Zweig ergibt eindimensionale stationäre Phase

\[
 (K_Lf)_+(sL)=e^{iLm/(2s\hbar)-i\pi/4}
 \sqrt{\frac{m}{sL}}\sqrt{\frac{p_*}{m}}\,f(p_*)+O(L^{-3/2}).
\]

Der Fehler gilt in \(\mathcal K\) gleichmäßig auf jedem kompakten \(s\)-Intervall in \((0,\infty)\), da die Impulsfunktionen und ihre Ableitungen glatt und kompakt getragen sind. Dies ergibt die skalierte Dichte

\[
 L\Pi_L(sL)\longrightarrow \frac{m}{s^2}g(m/s). \tag{2}
\]

Integration über \(s\in[a,b]\) liefert (1). Die glatten Testpakete sind dicht. Sowohl die Effekte der Zeitfenster als auch die Grenzprojektion \(\mathbf1_{\{m/b<P_z<m/a\}}\) haben Norm höchstens eins. Damit gilt (1) für jedes \(L^2\)-Paket. Die Dichteformel (2) gilt mit den oben angegebenen Regularitätsannahmen.

**Stromseite.** Sei \(Q_L=\mathbf1_{\{z>L\}}\) und \(p_L(t)=\|Q_L\psi(t)\|^2\). Für eine reguläre Lösung der minimal gekoppelten Schrödingergleichung gibt die Kontinuitätsgleichung den orientierten Ebenenfluss

\[
 \int_{aL}^{bL}\!dt\int_{\mathbb R^2} j_z(x_\perp,L,t)\,d^2x_\perp
 =p_L(bL)-p_L(aL),\qquad
 j_z=m^{-1}\operatorname{Re}\big(\overline\psi(-i\hbar\partial_z-qA_z)\psi\big). \tag{3}
\]

Dies setzt die üblichen Spuren und verschwindende Randterme im Unendlichen voraus. Für bloße \(L^2\)-Daten dient die rechte Seite als schwache Definition des integrierten Nettostroms. Nun sei in einer Vergleichseichung \(\|\psi(t)-U_0(t)\phi\|\to0\) für \(t\to+\infty\). Da \(Q_L\) eine Kontraktion ist, ändert der Ersatz durch \(U_0(t)\phi\) die rechte Seite um \(o(1)\). Für die freie Lösung ist

\[
 \|Q_L U_0(sL)\phi\|^2\longrightarrow\int_{m/s}^\infty g(p)\,dp .
\]

Tatsächlich ist \(U_0(t)^* Z U_0(t)/t=Z/t+P_z/m\). Die unitären Exponentialfunktionen dieses Operators konvergieren stark gegen jene von \(P_z/m\), wie die Weyl-Produktformel und \(e^{ikZ/t}\to I\) stark zeigen. Die Verteilungen konvergieren schwach. Die Schwelle \(1/s\) ist ein Stetigkeitspunkt, weil die Normalimpulsverteilung eine \(L^1\)-Dichte hat. Einsetzen bei \(a,b\) in (3) liefert genau (1). Dieser Schluss erfordert weder eine kugelförmige Detektorfläche noch eine punktweise positive Stromdichte in endlichem Abstand. Das und Nöth geben die entsprechenden freien Fernfeldasymptotiken an. [Das und Nöth, Gleichungen 26–27](https://arxiv.org/pdf/2102.02661)

## 3. Wellenoperator und strikte Eichkovarianz

Für einen statischen Hamiltonoperator \(H\) und \(U(t)=e^{-itH/\hbar}\) nehme man an, dass in einer Vergleichseichung der auslaufende Wellenoperator
\(W=\mathrm{s}\!-\!\lim_{T\to\infty}U(-T)U_0(T)\) auf dem freien Hilbertraum existiert. Er ist isometrisch und erfüllt \(U(h)W=WU_0(h)\), durch Verschieben der Grenzvariable. Die orthogonale Projektion auf diesen Streukanal ist \(P_{\rm out}=WW^*\). Eine normierte Wahl auf \(\mathbb R\cup\{\infty\}\) ist

\[
 E_L^W(B)=WE_L^0(B)W^*,\qquad E_L^W(\{\infty\})=I-P_{\rm out}. \tag{4}
\]

Die Intertwining-Identität und Abschnitt 1 geben die Zeitkovarianz. Für \(\psi=W\phi\) folgt aus der Definition \(\|U(t)\psi-U_0(t)\phi\|\to0\). Deshalb hat (4) die Fernfeldverteilung (1) des physikalischen Stroms. Die Herleitung benötigt keine asymptotische Vollständigkeit. Über einen ausgelassenen, physikalisch auslaufenden **anderen** Kanal liefert (4) keine Detektionsaussage. Das Gewicht \(I-P_{\rm out}\) beschreibt die Kanalwahl. In einer Dimension haben Baute, Egusquiza und Muga die eingehende und die auslaufende Variante verglichen und die Interpretation nahe der Wechselwirkungszone eingeschränkt. [Abschnitt II.C, Gleichungen 18–21](https://arxiv.org/pdf/quant-ph/0102005)

Für eine Präparation zum absoluten Zeitpunkt \(r\) und ein absolutes Fenster \(B\) verwendet man im statischen Vergleich \(E_r(B)=WE_L^0(B-r)W^*\) auf den endlichen Zeiten. Bei einer glatten, auch zeitabhängigen Eichung \(\lambda\) setzt man \(G(t)\psi=e^{iq\lambda(x,t)/\hbar}\psi\). In der transformierten Darstellung sind die Effekte \(E'_r(B)=G(r)E_r(B)G(r)^*\), die Zustände \(\psi'_r=G(r)\psi_r\) und die Entwicklung
\(U'(r',r)=G(r')U(r'-r)G(r)^*\). Die Born-Wahrscheinlichkeiten sind daher identisch, und \(U'(r',r)^*E'_{r'}(B)U'(r',r)=E'_r(B)\). Das gilt einschließlich des Atoms bei \(\infty\). Der Vergleichsoperator in dieser Darstellung ist \(G(r)W\). Der auslaufende Vergleichszustand zur Zeit \(t\) ist \(G(t)U_0(t-r)\phi\). So wird auch das asymptotische Bezugssystem transformiert. \(Q_L\) kommutiert mit \(G(t)\), der Strom (3) ist eichinvariant. Bei verschwindenden Feldern auf dem einfach zusammenhängenden Raum \(\mathbb R^3\) kann man global vom freien Repräsentanten \(W=I\) ausgehen.

## 4. Punktweise Zeitdichten für kurzreichweitige Streuung

Eine hinreichende konkrete Annahme ist, dass \(A(x),V(x)\) in einer statischen Eichung reell, glatt und räumlich kompakt getragen sind. Wähle wie in Abschnitt 2 ein glattes Impulspaket mit kompaktem Träger in \(p_z\ne0\). Dann erfüllt der Nettostrom der tatsächlichen Streulösung \(\psi(t)=U(t)W\phi\) sogar

\[
 L\int_{\mathbb R^2}\!j_z(x_\perp,L,sL)\,d^2x_\perp
 \longrightarrow \frac{m}{s^2}g(m/s)
 \quad (s>0). \tag{5}
\]

Zum Beweis schreibe \(D=H-H_0\). Dies ist ein Differentialoperator höchstens erster Ordnung mit glatten kompakt getragenen Koeffizienten. Auf seinem Träger und für große Zeiten ist der Impulsgradient der freien Phase \(x\cdot p-t|p|^2/(2m)\) betragsmäßig mindestens \(c t\), denn der Impulsträger meidet null. Wiederholte partielle Integration im Impuls, auch nach Ortsableitungen, ergibt \(\|DU_0(t)\phi\|_{H^2}=O_N(t^{-N})\) für jedes \(N\). Das Cook-Integral existiert auf dieser dichten Paketklasse und definiert \(W\) per Isometrie auf ganz \(L^2\). Ferner ist die Graphnorm von \(H\) äquivalent zur \(H^2\)-Norm. Dies folgt aus der Fourierabschätzung \(\|\nabla u\|\le\epsilon\|\Delta u\|+C_\epsilon\|u\|\) und der Beschränktheit der niedrigeren Koeffizienten. Deshalb ist \(U(t)\) gleichmäßig auf \(H^2\) beschränkt. Der Cook-Rest erfüllt

\[
 \|U(t)W\phi-U_0(t)\phi\|_{H^2}
 \le C\hbar^{-1}\int_t^\infty \|DU_0(v)\phi\|_{H^2}\,dv
 =O_N(t^{-N})
\]

für jedes \(N\), durch Wahl einer entsprechend höheren Potenz im Integranden. Das Spurtheorem schätzt die \(L^2\)-Normen der Ebenenspuren von Funktion und erster Normalableitung durch die \(H^2\)-Norm ab, gleichmäßig in \(L\) durch Translation. Für große \(L\) verschwindet \(A_z\) auf der Ebene. Cauchy–Schwarz in (3) zeigt daher, dass sich tatsächlicher und freier Ebenenstrom bei \(t=sL\) um \(O_N(L^{-N})\) unterscheiden.

Für den freien Strom transformiere man nur transversal und verwende im normalen Impuls die stationäre Phase aus Abschnitt 2. Die Wellenamplitude hat führenden Faktor \(\sqrt{m/(sL)}\,f(p_*)\) nebst Phase. Die Normalimpulsamplitude hat denselben Faktor mit \(p_* f(p_*)\). Ihr reelles inneres Produkt dividiert durch \(m\) gibt (5). Alle Fehler sind für \(s\) in einem kompakten Teilintervall von \((0,\infty)\) gleichmäßig. Ein beliebiger glatter Eichwechsel erhält (5) wegen der Invarianz des physikalischen Stroms.

## 5. Transversale Führung und der homogene Magnetfeldtest

Ein weiterer exakt behandelbarer Fall hat in einer geeigneten Eichung

\[
 H_{\rm ref}=H_\perp\otimes I+I\otimes P_z^2/(2m),
 \qquad A_z=0 ,
\]

wobei \(H_\perp\) selbstadjungiert ist und nur auf den transversalen Raum \(\mathcal K\) wirkt. Der Detektor erfasst die ganze Ebene. Das Maß ist \(I_\perp\otimes E^{{\rm ABK},z}_L\). Die Normierungsrechnung aus Abschnitt 1 gilt für jede, auch zwischen transversaler und longitudinaler Bewegung verschränkte Wellenfunktion. Die transversale Entwicklung kommutiert mit allen Detektoreffekten und verschwindet aus den longitudinalen Normen. Damit gelten Zeitkovarianz und (1), für die glatten longitudinalen Pakete auch (2) und (5). Für (5) genügt zunächst eine endliche Summe glatter longitudinaler Pakete mit festen transversalen Vektoren. Allgemein genügt die entsprechende glatte kompakte Trägerbedingung in der \(\mathcal K\)-Norm. Im inneren Produkt für den Strom hebt sich die gemeinsame transversale Unitäre exakt auf.

Im homogenen Magnetfeld parallel zur \(z\)-Achse erfüllt die symmetrische Eichung diese Form mit dem transversalen Landau-Hamiltonoperator. Abschnitt 3 transportiert das Maß auch in Eichungen mit \(A_z\ne0\). Dies behandelt explizit die in der Ausgangsarbeit untersuchte Feldgeometrie. Falls eine zusätzliche Störung einen auslaufenden Wellenoperator **relativ zu dieser Führung** besitzt, gilt die Konstruktion (4) mit \(U_{\rm ref}\) und die Zeitfenster-Aussage aus Abschnitt 2 auf diesem Kanal. Eine punktweise Aussage für eine gestörte Führung erfordert zusätzliche Spurenabschätzungen. [Das und Nöth, Abschnitt III, Gleichungen 28–34](https://arxiv.org/pdf/2102.02661)

Gewöhnliche Wellenoperatoren können bei langreichweitigen Feldern fehlen. Die Aussagen über (4) setzen den jeweils benannten Vergleichskanal voraus. Die weitergehende Messvorschrift dieser Bearbeitung und ihre eigenen Voraussetzungen sind auf der [Übersichtsseite](README.md) dokumentiert. [Unabhängige numerische Prüfung der freien Zeitfensterformel](check_output.txt)
