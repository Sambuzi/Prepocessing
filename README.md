# Progetto Preprocessing

Questo repository contiene script Python e dataset utilizzati per analisi esplorative, preprocessing e trasformazioni di serie temporali.

Breve panoramica dei file presenti:

- `BoxJenkins.csv`: dataset (serie temporale) usato negli esempi di Box-Jenkins / forecasting.
- `FilRouge.csv`: dataset di esempio usato per plot e test (sales).
- `jewelry.csv`: dataset utilizzato per analisi di frequenza / periodogramma.
- `traffico16.csv`: dataset di traffico con più colonne (`set2`, `ago1`, `ago2`, ...).

- `analisi_traffico.py` (attualmente `main.py`): script di analisi esplorativa focalizzato su due colonne (`ago1`, `ago2`) di `traffico16.csv`.
  - Calcola statistiche descrittive (media, deviazione standard, mediana, IQR) sulla colonna selezionata.
  - Esegue il test di normalità di Shapiro per decidere il metodo di ricerca outlier.
  - Identifica outlier sia con criterio basato sulla deviazione standard sia con metodo IQR, a seconda della distribuzione.
  - Produce boxplot comparativi e stampa a video statistiche e outlier per semplice controllo manuale.

- `box_jenkins_analysis.py` (attualmente `main2.py`): script per analisi e trasformazioni della serie temporale contenuta in `BoxJenkins.csv`.
  - Implementa trasformazioni comuni per serie temporali: differenziazione (lag 1 e stagionale), log-transform e plot delle serie trasformate.
  - Utile per diagnosticare trend/seasonalità e preparare la serie alla modellazione (ad es. ARIMA).
  - Contiene funzioni di utilità per il calcolo delle differenze e plot di confronto tra serie originali e trasformate.

- `diff.py`: utilità per differenziazione e inversione della differenziazione.
  - Contiene `difference()` per calcolare differenze con un dato lag e `invert_difference()` per ricostruire la serie originale.
  - Include un esempio end-to-end che mostra come differenziare, log-transformare, aggiungere predizioni semplici e invertire le trasformazioni per ottenere valori interpretabili.

- `freq.py`: analisi in frequenza tramite periodogramma su una colonna di `jewelry.csv`.
  - Calcola lo spettro di potenza (periodogram) e visualizza le componenti in frequenza.
  - Stampa la frequenza dominante rilevata e una stima del periodo (1/frequenza), utile per individuare ciclicità nella serie.

- `interpolate.py`: gestione dei valori mancanti e confronto di metodi di fill/interpolazione su `traffico16.csv`.
  - Mostra tecniche diverse per riempire gap: `ffill`, `bfill`, sostituzione con la media e interpolazione lineare.
  - Ricostruisce l'indice con righe mancanti (NaN) per simulare gap e confrontare visivamente i metodi.
  - Applica `seasonal_decompose` per separare componente osservata, trend, stagionalità e residuo; usa lo scarto residuo per diagnosticare outlier residui.

- `diff.py`, `freq.py`, `interpolate.py`: script di utilità per preprocessing e analisi (vedi sopra).

Dipendenze principali:

- `numpy`, `pandas`, `matplotlib`, `scipy`, `statsmodels`

Esempi di esecuzione:

```
python analisi_traffico.py
python box_jenkins_analysis.py
python diff.py
```

