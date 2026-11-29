/*
 * NARRATION.JS: Audio narration engine (API from Kokoro)
 * Text to spoken audio conversion
 */

import { KokoroTTS } from "https://cdn.jsdelivr.net/npm/kokoro-js/+esm"

const tts = await KokoroTTS.from_pretrained(
    "onnx-community/Kokoro-82M-v1.0-ONNX",
    {
        dtype: "q8",
        device: "wasm"
    }
)


//At this point, Kokoro is ready

window.speak = speak
window.generateAudio = generateAudio

const sidebarDoc = window.parent.document.getElementById("sidebar").contentDocument
sidebarDoc.getElementById("text-input").placeholder = " Send your question here"
sidebarDoc.getElementById("text-input").disabled = false
sidebarDoc.getElementById("send-button").disabled = false
//The above statements prevent the user from interacting with AI Video Tutor until Kokoro is ready
//Lesson segments are fully generated before it renders via the visual/audio engines
//This is to prevent a request from potentially getting ignored due to it being sent prematurely


/*converts text to a JavaScript object storing two things
* 1. The audio object (as a blob)
* 2. The audio duration
* This information (especially the latter) is needed for the visual engine to access to synchronize with illustrations
 */
async function generateAudio(text) {
    text = text.replaceAll('-',' minus ')
    text = text.replace('|', ' absolute value of ')
    const audio = await tts.generate(text, {
        voice: "am_liam"
    })
    return {
        blob: audio.toBlob(),
        duration: audio.audio.length / audio.sampling_rate
    }
}

//takes input as blob and plays it through audio output
async function speak(blob) {
    const audioPlayer = new Audio(URL.createObjectURL(blob))
    await audioPlayer.play()

    return new Promise(resolve => {
        audioPlayer.addEventListener("ended", () => {
            resolve()
        })
    })
}