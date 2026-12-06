# Bitácora del equipo (Handshake Log)

Equipo de 5 integrantes:

- Pareja 1 (léxico, gramática y AST): Estrada Romero Diana Valeria, Rangel Ruiz Uriel
- Pareja 2 (generador TAC y exportador): Hernandez Matias Joshue, Cortes Ramirez Rodrigo
- Integrante 5, Muñoz Perez Derek Henoch (visualizador del AST e interfaz Flet, rol de la "Pareja 3")

> Llenar cada hito en el momento en que pasa, con la hora real del commit/PR.

## H1 - Contrato del AST (hora 0:00 a 1:00)

- Hora real:PR #1 aceptado el 5 dic a las 13:39
- Commit / PR:PR #1 (commits 1 y 2)
- Quién lo subió:Estrada Romero Diana Valeria y Rangel Ruiz Uriel (abrió el PR Rangel Ruiz Uriel)
- Quién lo revisó y aprobó:Hernandez Matias Joshue
- Bloqueos que hubo:ninguno
- Cómo se resolvió:no aplica

## H3 - Parser funcional y render_ast_image (hora 1:00 a 3:00)

- Hora real:PR #2 aceptado el 5 dic a las 22:56; PR #3 aceptado el 6 dic a las 01:44; 
- Commit / PR:PR #2 (commit 5) y PR #3 (commits 6 a 9)
- Quién lo subió:PR #2 Muñoz Perez Derek Henoch; PR #3 Estrada Romero Diana Valeria y Rangel Ruiz Uriel
- Quién lo revisó y aprobó:PR #2 Rangel Ruiz Uriel; PR #3 Cortes Ramirez Rodrigo
- Bloqueos que hubo:desde la tablet no se podía subir la carpeta pruebas/errores
- Cómo se resolvió:se abrió la página de upload directo en la ruta pruebas/errores

## H5 - Primer compilador integrado (hora 3:00 a 5:00)

- Hora real:PR #4 aceptado el 6 dic a las 12:42; PR #5 aceptado el 6 dic a las 13:08
- Commit / PR:PR #4 (commits 3, 4 y 10 a 13) y PR #5 (commit 14)
- Quién lo subió:PR #4 Cortes Ramirez Rodrigo y Hernandez Matias Joshue; PR #5 Muñoz Perez Derek Henoch
- Quién lo revisó y aprobó:PR #4 Muñoz Perez Derek Henoch; PR #5 Estrada Romero Diana Valeria
- Bloqueos que hubo:ninguno
- Cómo se resolvió:no aplica

## H6 - Release v1.0-entrega (hora 5:00 a 6:00)

- Hora real:PR #6 aceptado el 6 dic a las 15:27; PR #7 aceptado el 6 dic a las 16:01
- Tag:v1.0-entrega
- Quién lo creó:Estrada Romero Diana Valeria
- Pruebas cruzadas corridas (salida de pruebas/correr_pruebas.py):pasan las 8 pruebas y los 3 de errores sacan su tac parcial (evidencias/salida_pruebas.txt)
- Capturas en evidencias/:5 capturas de la app (captura_*.png), revisadas por Hernandez Matias Joshue en el PR #7

## Pruebas cruzadas de caja negra

| Programa | Lo diseñó | Lo corrió | Resultado |
|---|---|---|---|
| pruebas/errores/e1_lexico.fi | Pareja 1 | Pareja 2 | marca el error lexico con linea y columna |
| pruebas/errores/e2_sintactico.fi | Pareja 1 | Pareja 2 | marca el error sintactico con linea y columna y el parser sigue con el resto del programa |
| pruebas/errores/e3_llave_faltante.fi | Pareja 1 | Pareja 2 | marca la llave faltante y saca su tac parcial |
