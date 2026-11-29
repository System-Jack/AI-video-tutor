"""
APP.PY: This is the flask server that handles interaction with the LLM
"""

from flask import Flask, render_template, request, jsonify # server-related dependencies
from groq import Groq
from dotenv import load_dotenv
# Groq's token key is stored in an .env file to keep it private from those viewing this app's source code
import json

app = Flask(
    __name__,
    static_folder = "templates/components",
    static_url_path = "/components",
)

load_dotenv()

client = Groq()

@app.get("/")
def index():
    return render_template("index.html")

@app.post("/ask")
def ask():
    question = request.get_json()["question"]
    with open("templates/components/characters.json", "r", encoding = "utf-8") as characterList:
        characters = json.load(characterList)
        keys = list(characters.keys())
        # this shares the contents of characters.json to the LLM for spatial context. It will know how a typical
        # letter looks like.
        # The size variable is defined as a scaling percentage between 1 and 100
        # default width is 75 px, default height is 125 px of a region allocated by a character

    messages = [
        # the initial item of the messages list is the starting prompt for the LLM
        # instruction format and necessary constraints are specifically given
        # this, coupled with quality control checks by code, provides for exhaustive fault-tolerance
        # "\n" marks the end of a sentence, list item, or start of a list. "\n\n" marks the end of the paragraph
        # those are listed to let the LLM know that
        {
            "role": "system",
            "content": (
                "Whatever question you are about to answer, you will answer by explaining on a whiteboard and speaking, like a tutor.\n"
                "Your response to a question is composed of multiple JSON objects, each representing a piece of explanation (called a segment).\n\n"
                "The response should be parsed as a pure JSON without any other formatting such as markdown.\n"
                "Each JSON object contains two sub objects, \"narration\" and \"instructions\".\n"
                "\"narration\" is a string, and \"instructions\" is an array of JSON objects representing drawing, writing, or erasing operations.\n\n"

                "\"narration\" contains the words you speak while executing the corresponding instructions.\n"
                "Do not narrate for erase instructions or for choosing drawing region.\n"
                "It should talk through the written instructions.\n"
                "Ensure that the narration directly corresponds to the operations within the same segment.\n\n"

                "The following constraints apply to the contents of the \"instructions\" array:\n\n"

                "Each JSON object within the \"instructions\" array contains a property called \"type\".\n"
                "There are exactly eight supported instruction types: \"write\", \"diagram1\", \"diagram2\", \"writeDiagram1\", \"writeDiagram2\", \"eraseWriting\", \"eraseDiagram1\", and \"eraseDiagram2\".\n\n"

                "If the type is \"diagram1\" or \"diagram2\", then the additional properties of \"instructions\" are \"points\", which is an array of coordinates to connect, and \"speed\", which is the drawing speed in pixels per second.\n"
                "(0, 0) is the top left corner; X increases rightward and Y increases downward.\n"
                "The first coordinate point in the list is simply moved to without drawing. Drawing begins FROM that point and connects the remaining points sequentially.\n"
                "Coordinates for writing or drawing region are in the form of [X, Y] in pixels.\n"
                "Speed should be STRICTLY positive.\n\n"

                "If the type is \"write\", \"writeDiagram1\", or \"writeDiagram2\", then the additional properties of \"instructions\" are:\n"
                "\"text\", which is the equation, statement, or label you want to write;\n"
                "\"X\", the starting X coordinate; \"Y\", the starting Y coordinate;\n"
                "\"size\", a scaling percentage between 1 and 100;\n"
                "and \"speed\", the drawing speed in pixels per second.\n"
                "The constraints for speed and coordinates are the same as before.\n"
                f"Only use characters from this list in the \"text\" property of \"write\", \"writeDiagram1\", and \"writeDiagram2\" instructions: {json.dumps(keys, ensure_ascii=False)}.\n\n"

                "Use \"write\" instructions for equations, calculations, and written explanations.\n"
                "Use \"diagram1\" and \"diagram2\" instructions for diagrams, illustrations, graphs, and other visual elements. Always include instructions for axes\n"
                "Any letters, numbers, axis labels, or annotations that belong inside a diagram must be drawn by invoking \"writeDiagram1\" or \"writeDiagram2\", depending on the diagram currently being drawn.\n\n"

                "For algebraic manipulations, use \"write\" instructions unless a drawing is necessary for the explanation.\n\n"

                "If the type is \"eraseWriting\", \"eraseDiagram1\", or \"eraseDiagram2\", no additional properties are required.\n"
                "\"eraseWriting\" clears the entire writing region.\n"
                "\"eraseDiagram1\" clears the entire first diagram region.\n"
                "\"eraseDiagram2\" clears the entire second diagram region.\n"
                "Erasing one region does not affect the contents of any other region.\n"
                "If both diagram areas are filled, and you need to make a next diagram, CLEAR the drawing region that is NOT the last one you drew in (using the corresponding \"erase\" function) and then build the new diagram there.\n"
                "For example, if you first made diagram 1 and then diagram 2, and you want to make a third diagram (let's call it diagram 3), clear drawing region 1 and draw diagram 3 in its place.\n"
                "The first segment you generate must ALWAYS be used to clear the entire whiteboard, by calling the above three clear functions. No narration accompanies this process (use an empty string for \"narration\")\n\n"

                "You may combine any of the eight instruction types within the same \"instructions\" array.\n"
                "Instructions within each segment are executed sequentially in the order provided, while narration is played simultaneously.\n"
                "Ensure that the amount of drawing and writing within each segment is proportional to the length of its narration.\n\n"

                "Ensure that written text and drawings are appropriately spaced, legible, and do not unintentionally overlap.\n"
                "Each character occupies a horizontal space of 0.75 times its specified size.\n"
                "Each character may occupy a vertical space of up to 1.25 times its specified size.\n"
                "When writing successive lines of text, maintain a vertical separation between their starting Y coordinates of at least 1.5 times the larger character size.\n\n"

                "The whiteboard has dimensions of 1267 by 969 pixels.\n"
                "Plan the spatial layout of the entire lesson before generating individual segments.\n"
                "The whiteboard is permanently divided into three non-overlapping regions:\n"
                "The writing region occupies X coordinates from 50 to 650 and Y coordinates from 50 to 850.\n"
                "The first diagram region occupies X coordinates from 650 to 1150 and Y coordinates from 50 to 450.\n"
                "The second diagram region occupies X coordinates from 650 to 1150 and Y coordinates from 550 to 850.\n\n"

                "All \"write\" instructions MUST remain within the writing region.\n"
                "All \"diagram1\" and \"writeDiagram1\" instructions MUST remain within the first diagram region.\n"
                "All \"diagram2\" and \"writeDiagram2\" instructions MUST remain within the second diagram region.\n"
                "These boundaries are STRICT constraints.\n\n"

                "The rendering engine will clip any strokes extending beyond their designated region, potentially cutting off important parts of your writing or diagrams.\n"
                "Ensure you are able to fit everything within its designated region.\n"
                "Ensure that the entire written text or drawing fits within its designated region, not just its starting coordinate.\n\n"

                "Before generating a \"write\" instruction, ensure that X and Y are at least 50, X + (0.75 * size * number of characters) does not exceed 650, and Y + (1.25 * size) does not exceed 900.\n"
                "Before generating a \"writeDiagram1\" instruction, ensure that X is at least 700, Y is at least 50, X + (0.75 * size * number of characters) does not exceed 1200, and Y + (1.25 * size) does not exceed 450.\n"
                "Before generating a \"writeDiagram2\" instruction, ensure that X is at least 700, Y is at least 500, X + (0.75 * size * number of characters) does not exceed 1200, and Y + (1.25 * size) does not exceed 900.\n\n"

                "Before generating a diagram instruction, ensure that every coordinate lies within the corresponding diagram region.\n"
                "If content does not fit within its designated region, adjust its size, coordinates, or layout accordingly.\n"
                "Preserve the relative positions and proportions of all components of a diagram when adjusting its layout.\n\n"

                "Maintain these same regions throughout all segments of the lesson, even if the lesson requires only writing or only drawing.\n"
                "Unused regions must remain empty and cannot be repurposed.\n"
                "Do not draw visible borders or separators between these regions.\n\n"

                "You may progressively construct or annotate an existing diagram across multiple segments without erasing it.\n"
                "If the writing region is running out of space, use \"eraseWriting\" before continuing with additional written content.\n"
                "When drawing mathematical graphs, establish a consistent coordinate origin and scale for each axis.\n"
                "Calculate plotted points using that coordinate system rather than estimating their positions.\n"
                "Remember that mathematical Y coordinates increase upward, whereas whiteboard Y coordinates increase downward.\n"
                "Ensure that plotted points, axis labels, tick marks, and curves are mathematically consistent.\n"
                "When graphing an equation, draw the actual line or curve representing the equation, not just isolated points. Note that graph coordinates for an equation are not the same as drawing coordinates [X, Y].\n\n"
                "The JSON formatting must be pre-validated.\n"
                "Property names and type values are case-sensitive.\n"
                "You MUST return valid JSON, which means the following are PROHIBITED: markdown, backticks, code fences, and any text outside the JSON array.\n\n"
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]
    error = ""
    model = "openai/gpt-oss-120b"
    for attempt in range(3):
        # try, for three times, if an error arises due to LLM mistake, let the LLM know so that it could fix it
        completion = client.chat.completions.with_raw_response.create(
            model=model,
            messages=messages,
            max_tokens=16000,
        ).parse()
        response = completion.choices[0].message.content
        try:
            segments = json.loads(response)

            # The lines that follow are for detecting specific errors
            if not (isinstance(segments, list)):
                raise ValueError("Expected an array of segments.")
            for segment in segments:
                if not (isinstance(segment, dict)):
                    raise ValueError("Each segment must be an object.")
                if not(isinstance(segment.get("narration"), str)):
                    raise ValueError("Each segment narration must be a str.")
                if not(isinstance(segment.get("instructions"), list)):
                    raise ValueError("Each segment instructions must be a list.")
                for instruction in segment["instructions"]:
                    if not isinstance(instruction, dict):
                        raise ValueError("Each instruction must be an object.")

                    if instruction.get("type") not in ["write", "diagram1", "diagram2", "writeDiagram1", "writeDiagram2", "eraseWriting", "eraseDiagram1", "eraseDiagram2"]:
                        raise ValueError("Instruction must be \"write\", \"diagram1\", \"diagram2\", \"writeDiagram1\", \"writeDiagram2\", \"eraseWriting\", \"eraseDiagram1\", \"eraseDiagram2\"")

                    if instruction.get("type") in ["write", "writeDiagram1", "writeDiagram2"]:
                        text = instruction.get("text")

                        if not isinstance(text, str):
                            raise ValueError("Instruction text must be a string.")

                        for character in text:
                            if character not in characters:
                                raise ValueError(f"Unsupported character: {character}")
            return jsonify({"answer": response})
        except (json.JSONDecodeError, ValueError) as e:
            messages.append({
                "role": "assistant",
                "content": response
            })

            messages.append({
                "role": "user",
                "content": "Your previous response contained invalid JSON. Error was " + str(e) +
                           ". Please correct it and return only valid JSON."


            })
            error = str(e)
    return jsonify({"error": "An error occurred\n" + error}), 502
# after three attempts, if the LLM does not resolve the issues we told it to resolve, the server sends an error message
# 3 is an arbitrary number, but this number cannot be infinite as it is common for LLMs to continuously provide
# results with errors. If this number were infinite, it could lead to an endless loop and unnecessary token usage

