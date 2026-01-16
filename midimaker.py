import mido
import csv

# Función para convertir números MIDI a frecuencias en Hz
def midi_to_frequency(midi_note):
    return 440.0 * (2.0 ** ((midi_note - 69) / 12.0))

# Leer el archivo MIDI
midi_file = 'tu_archivo.mid'
output_csv = 'output.csv'

# Procesar el archivo MIDI
with mido.MidiFile(midi_file) as midi:
    notes = []
    current_time = 0

    for msg in midi:
        current_time += msg.time  # Tiempo acumulado para eventos
        if msg.type == 'note_on' and msg.velocity > 0:  # Inicio de una nota
            frequency = midi_to_frequency(msg.note)
            notes.append((frequency, current_time))
            current_time = 0

# Guardar los datos en un archivo CSV
with open(output_csv, mode='w', newline='') as file:
    writer = csv.writer(file)
    # writer.writerow(['Frecuencia', 'Duración'])  # Cabecera
    for note in notes:
        writer.writerow(note)

print(f"Archivo CSV generado: {output_csv}")