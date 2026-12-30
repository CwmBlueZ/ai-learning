nome_studente = "Alessandro"

ore_settimanali = 6.0

obiettivo = "Ai Engineer"

attivo = True 

print(f"Studente: {nome_studente} | Obiettivo: {obiettivo}")

print(f"Ore previste a settimana: {ore_settimanali} | Attivo: {attivo}")

competenze = ["Python","Git","SQL","Pandas"]

competenze.append("Scikit-learn")

print("\nCompetenze da acquisire:")

for indice, skill in enumerate(competenze, start=1):
	print(f"       {indice}.{skill}")

profilo = {
	"nome": nome_studente,
	
	"settimana": 1,
	
	"ore_completate": 4.0,

	"target_ore": ore_settimanali,
}

progresso = (profilo["ore_completate"] / profilo["target_ore"]) * 100

print(f"\nProgresso settimanale: {progresso:.1f}%")

if progresso >= 100:
	print("Obiettivo settimanale raggiunto!")

elif progresso >=50:
	print("Ottimo ritmo, sei oltre la metà!")

else:
	print("Buon inizio, continua così!")

totale_ore = 0.0

#sessioni = ["Sessione 1","Sessione 2","Sessione 3","Sessione 4"]

#Sessione1 = {"giorno" : "lunedì" , "ore" : "1.5" }
#Sessione2 = {"giorno" : "mercoledì" , "ore" : "0.5" }
#Sessione3 = {"giorno" : "giovedì" , "ore" : "2.0" }
#Sessione4 = {"giorno" : "sabato" , "ore" : "1.0" }

#for indice, session in enumerate(sessioni, start=0):
#    print(f"   {indice}.{session} ->")

sessioni = {
    "Sessione 1": {"giorno": "lunedì", "ore": 1.5},
    "Sessione 2": {"giorno": "mercoledì", "ore": 0.5},
    "Sessione 3": {"giorno": "giovedì", "ore": 2.0},
    "Sessione 4": {"giorno": "sabato", "ore": 1.0},
}

for indice, (nome, dati) in enumerate(sessioni.items(), start=1):
    print(f"   {indice}. {nome} -> {dati['giorno']} ({dati['ore']} ore)")
    totale_ore = totale_ore + dati['ore']

print(f"Totale ore studiate = {totale_ore}")
    
