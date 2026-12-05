# Actualización del portfolio de Diego Yanes Garcia

## Encargo para Codex

Actualiza mi portfolio para **Career Assignment: Portfolio Update** de Rize. La tarea aparece en Algorithms y Frontend Development con el mismo texto, vale 10 puntos por entrega y vence el domingo **13 de diciembre de 2026 a las 11:59 p. m. EST**. Quiero usar el mismo portfolio con los dos proyectos. Prepara también el PDF actualizado del résumé y dos documentos de reflexión, uno por curso, para que cada entrega destaque el proyecto que corresponde.

- **Repo del portfolio** [diegooyanes/diegoyanes-portfolio](https://github.com/diegooyanes/diegoyanes-portfolio), rama principal `main`.
- **URL pública** [Portfolio de Diego](https://diegooyanes.github.io/diegoyanes-portfolio/). Usa esta ruta de GitHub Pages. El README actual contiene instrucciones antiguas para otra URL.
- **Archivos de partida** `index.html`, `styles.css` y `assets/Diego_Yanes_Resume.pdf`. Es un sitio estático en HTML y CSS. Mantén su estilo, su estructura y la navegación.
- **Quita la foto del portfolio.** Elimina el `<img>` que usa `assets/diego-yanes-profile.png` y el bloque visual que lo contiene. Retira el PNG de la versión actual del sitio cuando compruebes que ya no tiene referencias. Ajusta el CSS para que el encabezado se vea equilibrado y sin hueco en escritorio y móvil. Mantén mi nombre y la información de perfil que siga siendo útil. La instrucción se aplica al sitio actual, sin reescribir el historial Git.
- Retira las tarjetas de **CanaryChat** y **Gold Price Predictor**. Conserva sus repositorios. Actualiza el texto que dice que hay dos proyectos.
- Publica tres tarjetas en este orden: **Student Task Planner**, **Tile Floor Pattern** y **Soccer Stats Pipeline + API**. El tercer proyecto cubre el mínimo de tres de la rúbrica y muestra habilidades de backend y datos.
- Cada tarjeta debe incluir una descripción clara del problema, mi contribución, qué tecnologías utilicé, un reto concreto y un enlace al código. Añade una demo funcional o capturas reales con texto alternativo. Mantén About, Skills y Contact fáciles de encontrar. Agrupa las habilidades por categoría e incorpora las nuevas tecnologías que están respaldadas por los proyectos.
- Trabaja en una rama de actualización y revisa el diff. Usa el flujo de GitHub Pages que ya tiene el repositorio. Deja un PR listo para revisar si los cambios requieren que yo apruebe el merge o la publicación.

## Frontend Development — Student Task Planner

**Código:** [student-task-planner](https://github.com/diegooyanes/student-task-planner)  
**Demo:** [Student Task Planner en Vercel](https://student-task-planner-nine.vercel.app/)  
**Fuentes:** README, `package.json` y código del repositorio. La propuesta de Part 1 sirve para explicar la motivación. Usa el repo final para verificar las funciones implementadas.

Construí una aplicación web para organizar en un solo sitio las tareas que llevo de Rize, Canvas y otras clases. Los usuarios introducen las tareas manualmente. Pueden registrarse, iniciar sesión, crear y editar tareas, filtrarlas por estado, marcarlas como hechas y borrarlas. El inicio muestra los próximos plazos y festivos de EE. UU. Las cuentas normales acceden a sus propias tareas y las de administrador pueden gestionar las de varios usuarios.

- **Tecnologías** React, TypeScript, Vite, React Router, React Context, CSS, Supabase Auth y PostgreSQL con Row Level Security, Nager.Date, Vitest, React Testing Library y Vercel.
- **Reto técnico** Mantener sincronizadas las sesiones, la lista y el resumen de tareas entre rutas. `AuthContext` sigue la sesión y `TaskContext` actualiza las tareas tras las operaciones. Las políticas de Supabase controlan el acceso a los registros. La API de festivos tiene estados de carga, vacío y error con botón Retry.
- **Pruebas** El README registra 15 pruebas aprobadas, lint y build el 2 de diciembre, más comprobaciones manuales de autenticación, persistencia tras refrescar, separación entre dos cuentas y permisos de administrador. Si mencionas esos resultados, atribúyelos a la verificación del repo o vuelve a ejecutar las pruebas.
- **Capturas reales** `docs/screenshots/home-desktop.png`, `docs/screenshots/tasks-desktop.png` y `docs/screenshots/tasks-mobile.png`. Usa Home y Tasks para mostrar cómo funciona aunque la demo pida sesión. Revisa que los datos visibles sean apropiados para un sitio público.
- **Contribución** En el README expliqué que usé IA para entender Supabase y como apoyo en autenticación, almacenamiento y CSS responsive. Revisé el código y comprobé personalmente la experiencia en diferentes tamaños y los flujos de login, tareas y permisos. Conserva esa atribución en los materiales que expliquen mi proceso.

**Descripción larga para portfolio y reflexión**

> I built Student Task Planner to keep assignments from Rize, Canvas, and my other classes in one place. Students enter their assignments, set due dates, and track what they have completed. I used React and TypeScript for the interface, Supabase for sign-in and task storage, and Nager.Date to show upcoming U.S. holidays. One challenge was keeping tasks in sync across pages while making sure each student could only access their own tasks. I tested task changes, login, and permissions. This project combines my interest in practical software with skills in frontend development, working with data, and testing.

**Résumé, máximo dos líneas de descripción en el PDF**

> Built a responsive React and TypeScript task planner with Supabase authentication, user-specific CRUD, and an external holiday API.

## Algorithms — Tile Floor Pattern

**Código original:** [LeetCode Playground](https://leetcode.com/playground/WR2FTvPo)  
**Fuente principal:** [Final Project Part 3 Technical Interview.docx](https://chatgpt.com/library?file_id=libfile_e54274078628819194fa7ed71d97ab03&account_id=personal).  
**Vídeo de entrega:** [Diego_Yanes_Tile_Floor_Entrega.mp4](https://chatgpt.com/library?file_id=libfile_717224cbabac8191b9dea03c4fd23a36&account_id=personal). Puedes usarlo como referencia para una visual. Para el sitio, usa una captura limpia del código o un diagrama exacto con las tres configuraciones para 2×3.

- Cuento cuántas formas hay de cubrir un piso de 2×n con fichas de dominó de 2×1, sin superponerlas. Si el primer bloque es vertical, queda un piso de ancho n−1. Si comienza horizontal, hay que colocar otra horizontal debajo y queda un piso de ancho n−2. Esos casos dan la recurrencia `ways(n) = ways(n-1) + ways(n-2)`, con `ways(0) = ways(1) = 1`.
- En la entrevista comparé la recursión directa, que repite cálculos y tiene cota temporal O(2^n) y pila O(n), con programación dinámica iterativa en Python. La implementación final recorre los anchos una vez y guarda solo los dos últimos resultados. O(n) tiempo y O(1) valores auxiliares bajo el modelo habitual de operaciones aritméticas de coste constante. Los enteros exactos de Python crecen con el resultado. La memoización y fast doubling se discutieron como alternativas.
- Casos de comprobación: `0 → 1`, `1 → 1`, `2 → 2`, `3 → 3`, `5 → 8`, `10 → 89`. El rango de entrada asumido es n entero no negativo.
- En la búsqueda de GitHub no apareció un repositorio específico de Tile Floor. Para dar un enlace al código en GitHub, crea una carpeta `projects/tile-floor-pattern/` dentro del propio repo del portfolio con `tile_floor.py` y un `README.md` que explique problema, contribución, stack, casos límite y complejidad. Prueba los seis casos y enlaza a esa carpeta desde el sitio, además de conservar el enlace a LeetCode. Usa la solución aprobada de mi documento:

```python
def tile_floor(n):
    """Return the number of ways to tile a 2-by-n floor."""
    if n <= 1:
        return 1

    two_back = 1
    one_back = 1

    for width in range(2, n + 1):
        current = one_back + two_back
        two_back = one_back
        one_back = current

    return one_back
```

**Descripción larga para portfolio y reflexión**

> In my Algorithms technical interview project, I wrote a Python function that counts how many ways dominoes can cover a floor with two rows. I started with a recursive solution and saw that it calculated the same widths several times. I then used bottom-up dynamic programming and kept only the two most recent counts. I tested the empty floor, small examples, and larger widths. This project combines Python, problem-solving, and technical communication. I had to explain where the recurrence came from and why the final version uses less time and space.

**Résumé, máximo dos líneas de descripción en el PDF**

> Implemented a Python domino-tiling algorithm using bottom-up dynamic programming and explained its complexity and edge cases in a technical interview.

## Tercer proyecto — Soccer Stats Pipeline + API

**Código y README:** [soccer-stats-pipeline](https://github.com/diegooyanes/soccer-stats-pipeline). El proyecto utiliza Python para cargar resultados de fútbol internacional y eventos de gol desde CSV en SQLite, validar la calidad de los datos y servir resultados con FastAPI. Incluye consultas SQL. Un reto fue conservar correctamente partidos que comparten fecha y equipos en los datos originales. Para la tarjeta, usa una captura real de la documentación interactiva de FastAPI o de una consulta ejecutada sobre los datos. Si necesitas generar la captura, usa el procedimiento del README y registra qué comprobaste.

## Entregables y revisión

1. **Portfolio actualizado.** Comprueba las tres tarjetas y sus enlaces, las capturas, el PDF descargable y la versión móvil. Verifica que el sitio no muestra mi foto en ningún tamaño. Corrige la ruta pública del README si está desactualizada.
2. **Résumé actualizado en inglés, preferiblemente de una página.** Usa como base la versión pública actual en `assets/Diego_Yanes_Resume.pdf` o su fuente editable si la encuentras. El PDF actual tiene CanaryChat y Gold Price Predictor en Projects. Sustituye esas dos entradas por los dos finales, con enlaces públicos. Preserva educación, experiencia y liderazgo. Si hace falta ganar espacio, compacta primero las otras entradas y revisa que las dos descripciones nuevas ocupen como máximo dos líneas cada una. Mantén el PDF público sin número privado. Actualiza el archivo que abren los botones del portfolio y déjame una copia para cargar al curso.
3. **Dos documentos de reflexión en inglés claro, uno por asignatura.** Pon al principio “I am using my custom portfolio website for this assignment.” Añade el enlace al portfolio y la descripción larga del final que corresponde a ese curso. Después, pega el contenido del résumé actualizado tras un salto de página. Si tienes mi entrega anterior de *Differentiated Skill Stack*, ajusta la reflexión de cada curso a sus términos. Las descripciones de arriba proponen conexiones a habilidades concretas y evitan atribuir palabras a una entrega anterior que todavía no se ha comprobado.
4. **Entrega en Canvas.** En cada tarea usaré la misma URL del portfolio. El documento de esa clase incluirá la reflexión y el résumé actualizado, para cubrir tanto la lista de entregables como los pasos detallados. Si Canvas ofrece un espacio para el PDF por separado, usaré la copia actualizada. Déjame los enlaces y archivos listos para que yo haga ambas entregas.
