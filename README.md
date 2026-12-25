# AI-Based Sign Language Recognition System

A local browser prototype for recording and recognizing a small set of static hand poses. Python and MediaPipe extract hand landmarks. A nearest-neighbor method compares them with saved examples. HTML, CSS and JavaScript provide the interface.

See GUIDE.md for setup. Run Start.bat and open the local address. Start the camera, hold a pose and click Save A through Save E. Collect at least 20 varied examples per label, then watch the predicted label update.

The labels are custom. Use a reliable reference for the sign language you want to demonstrate. This prototype does not recognize full sign languages or moving signs. Unfamiliar gestures can be misclassified.

## Files

- app.py runs the local Flask server and landmark matching.
- index.html contains the browser interface.
- mode.txt selects the sign workflow.
- requirements.txt lists Python dependencies.
- Start.bat installs dependencies and launches the server.

Samples are saved locally in gesture_samples.npz. Delete that file while the server is stopped to start over. Keep it and .venv out of GitHub.
