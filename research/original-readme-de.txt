THE COSMIC LUNG HYPOTHESIS – VERSION 2.3
Mathematische Herleitung und reproduzierbares Spielzeugmodell
Stand: 7. Dezember 2026

DATEIEN
- Cosmic_Lung_Hypothesis_v2_3_Derivation.docx: editierbares Manuskript
- Cosmic_Lung_Hypothesis_v2_3_Derivation.pdf: PDF-Fassung des Manuskripts
- Cosmic_Lung_Toy_Model.py: Python-Code der homogenen numerischen Integration
- Cosmic_Lung_Toy_Model_Results.csv: Zeitreihe mit 5.000 Stützstellen
- Cosmic_Lung_Toy_Model_Figure.png: Abbildung der Skalaroszillation und Sektordynamik
- Cosmic_Lung_Toy_Model_Summary.txt: numerische Endwerte und Erhaltungsresiduen

WAS DAS MODELL TUT
Das Basismodell verwendet eine kovariante Wirkung mit einem k-essence-Skalarfeld und zwei drucklosen Materiesektoren, die mit entgegengesetzten Vorzeichen konform an dasselbe Feld koppeln. Daraus folgen die Einstein-Gleichungen, die skalare Bewegungsgleichung und die beiden Kontinuitätsgleichungen. Für die komovierenden Dichten gilt exakt:

  rho_A * rho_B * a^6 = konstant.

Die Skalaroszillation kann die Richtung der sektoralen Energieaustausch-Terme umkehren. Die Sektoren übertragen in diesem Minimalmodell jedoch nicht direkt Materie voneinander; jeder Sektor tauscht Energie mit dem gemeinsamen Skalarfeld aus.

WICHTIGE GRENZEN
- Die Simulation ist dimensionslos und illustrativ; sie ist kein Fit an kosmologische Beobachtungsdaten.
- Das numerische Basismodell enthält keine Loop-Quantum-Cosmology-(LQC)-Korrektur, keinen Gauss-Bonnet-Term und keine zweite Raumzeit.
- Die im Manuskript diskutierte LQC-Bounce-Gleichung ist eine zusätzlich importierte effektive Quantengravitationskorrektur, nicht aus der Baseline-Wirkung hergeleitet.
- Die optionale Skalar-Gauss-Bonnet-Erweiterung bietet einen Mechanismus für krümmungsinduzierte Skalarisierung, beweist aber weder einen Planck-Dichte-Bounce noch einen Schwarz-Weißloch-Übergang.
- Die Basistheorie beschreibt zwei Materiesektoren auf einer Raumzeit. Zwei unabhängige Mannigfaltigkeiten und ein direkter A-zu-B-Transfer sind nicht hergeleitet.
- Kleine numerische Residuen bestätigen nur die korrekte Integration der implementierten Gleichungen, nicht die physikalische Wahrheit der Hypothese.

AUSFÜHRUNG
Benötigt: Python 3, numpy, scipy, matplotlib.
Installation (falls Pakete fehlen):
  python -m pip install numpy scipy matplotlib

Ausführung:
  python Cosmic_Lung_Toy_Model.py --output results --t-end 100

Die Beispielsparameter stehen am Anfang der Funktion run() im Python-Skript. Sie sind reine dimensionslose Demonstrationswerte und keine empirisch bestimmten Parameter.

NUMERISCHE REFERENZWERTE DER BEISPIELRECHNUNG
Integrationsintervall: t = 0 bis 100
End-Skalenfaktor: a(100) = 10.3137148889
End-Skalarfeld: chi(100) = 0.00167625716
End-Hubbleparameter: H(100) = 0.009545302696
Schallgeschwindigkeit zum Quadrat: 0.999186765 bis 1
Nullstellen des Skalarfeldes: 64 (ungefähr 32 Schwingungen)
Maximaler relativer Drift von rho_A rho_B a^6: 8.99e-15
Maximaler relativer Gesamt-Kontinuitätsrest: 1.32e-15

Die Referenzwerte beziehen sich ausschließlich auf die angegebenen dimensionslosen Anfangsdaten und Parameter.
