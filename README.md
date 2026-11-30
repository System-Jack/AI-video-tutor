# AI-video-tutor

Problem: Whenever I'm stuck on a topic, want a clear explanation of something, I turn to YouTubers like The Organic Chemistry Tutor and Khan Academy. However, for specific questions or topics they don't cover, I might not be able to leverage those resources, especially since they typically cover curriculum for high schoolers and content from elementary college courses, and not necessarily erudite CS courses that I will take in the near future. I could always turn to AI, but it usually outputs verbose messages, which isn't ideal for people who don't feel like reading large text or learn better through engaging visuals. (as copied from the homework assignment).

Solution: I plan to build an AI video tutor which replicates the style of Khan Academy and The Organic Chemistry Tutor. 

Goal: This could eventually extend to an audiovisual AI interface for those who need long requests from an AI but don't prefer to read verbose messages. (as copied from the homework assignment).

MVP (the "Do" cell from my Eisenhower Matrix: 
- User should prompt the tool with their question and the AI responds in the form of a live visual demonstration 
- AI must talk and provide sound output while it draws as if Khan Academy is answering the question live
- The AI needs to make penstrokes, not output text on the fly, else that defeats part of the purpose

LIVE DEMO OF THE MVP: https://www.youtube.com/watch?v=dJM3zckDQw4

Future plans (the "Schedule" part of my Eisenhower Matrix):
- Varied pen colors
- Ability to interrupt the AI and change course
- Download video explanations
- File and voice input, if voice input is incorporated the user should be able to interrupt the AI whenever
- **Closed captions (CURRENTLY IMPLEMENTED ON TOP OF MVP)**
- Users create accounts
- (Later) Give the user ability to draw on the whiteboard and collaborate with the AI, to make the learning feel conversational.
- (Later) Turn this from a specific tutoring-focused app into a full interface where users can interact with AI LLMs in audio-visual format

(Later) means will be implemented in Version 3.0 instead of 2.0, etc., relatively less urgent

Other miscellaneous features (from my "Delete" part of my Eisenhower Matrix):
- Light mode / Dark mode
- Multiple voices
- Practice problems, games
- Other miscellaneous features

Tech stack (as of the MVP):
- HTML --> displaying the user interface
- CSS --> Visual formatting for the user interface
- JavaScript --> used to build the audio (narration) and visual (drawing/writing) engines, and used for functionality of UI elements
- Python --> used for communication between the client and server
- Flask --> Python framework to enable coding the client-server link in Python
- Groq --> LLM API (uses one of OpenAI's free models) that allows for the LLM to generate audiovisual instructions. This is what the MVP uses as of now.
- KOKORO --> audio API that provides human-like voiceover
- JSON --> the format of instructions that the LLM sends and the audio/visual engines are able to comprehend. In addition, this is used to render character drawing instructions (stored in a static ``characters.json`` file)
- DOTENV --> needed to be able to privately store the LLM's API key and retrieve it from that private source into server environment
- WEBSTORM --> The IDE that contains all the code
- GIT --> used for tracking local version control
- GITHUB --> used for storing version control on the cloud
- GITIGNORE --> used to ignore private files such as ``.env``s in committing/pushing process
- CHATGPT --> generated writing "font" (``characters.json``) and used as a tutor/guide for the project. The former HAD to be done via AI generation as the process relied on generating several arbitrary coordinate values (for DOZENS of supported characters) for the drawing engine to connect and ultimately draw the character.

Roadmap (UPDATED as per MVP journey):
1. Plan the project, defining the problem, Eisenhower matrix, Tech stack, initial roadmap, etc.
2. Code the sidebar using HTML (bare UI), CSS (aesthetics/formatting), and JavaScript (event listeners)
2. Code the canvas using HTML (bare UI) and CSS (aesthetics/formatting). Integrate both into index.html (main frontend) and format its overall layout using CSS
3. Come up with the initial/basic format of JSON instructions 
4. Start coding the visual engine (JavaScript of canvas.html). At this point, the app needs to draw by connecting coordinates from JSON input
5. Code in Python, connect the LLM API, and begin communication with the server and client. Engineer the prompt to output JSON instructions in a specific format that the visual engine can understand
6. Code the writing portion by introducing ``characters.json`` to store character drawing / writing instructions
7. Work on passing LLM output onto the visual engine
8. Integrate Kokoro (audio API) and code the audio/narration engine
9. Synchronize narration and visuals
10. Quality control, output enhancements, and bug fixes (includes modification to the LLM prompt)
11. Code documentation and cleanup
11. Implement closed captions (schedule feature)
12. Continuously improve the app by adding more schedule features, stress test the application for boundary cases, and fix more issues that arise

Roadmap (AS PER COMMIT HISTORY):
1. Add necessary planning documents and project metadata
2. Complete sidebar.html
3. Complete canvas.html, integrate both into index.html
4. Implement the visual engine (drawing only)
5. Create a gateway for the LLM output to be passed into visual engine  
6. Create a "font" for deterministic writing (stored into ``characters.json``), create functions that mimic live "writing" that refer to this font
7. Audio narration + synchronization + extensive quality control (error handling, output enhancements, prompt re-engineering, etc.) + code documentation and cleanup. MVP is ready at this point
8. Add "schedule feature": closed captions

