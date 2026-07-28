# AI- interactive chatbot
A voice assistant that listens to speech, transcribes it to text using RealtimeSTT, generates a response using the Cohere AI API, and speaks the reply back using RealtimeTTS.

# rate_limit_test.py — 
a small isolated test script we used to check if Cohere's API was working on its own, separate from the full assistant, to debug the rate-limit issue.

# realtimesst.log — 
an automatically generated log file created by RealtimeSTT, recording internal details about its runs (not something you wrote yourself).

# test_cohere.py —
our first standalone test to confirm the Cohere API connection and key were working correctly.
# test_stt.py — 
our first standalone test for RealtimeSTT, confirming your microphone could be transcribed into text.

# test_voice.py — 
a standalone test confirming RealtimeTTS/System voice could actually produce spoken audio on your machine.

# voice_assistant.py —
the main, complete program: combines all three pieces together (RealtimeSTT for listening, Cohere for generating a response, RealtimeTTS for speaking it back) into your actual working voice assistant.

