import time
import azure.cognitiveservices.speech as speechsdk


def from_file():
    speech_config = speechsdk.SpeechConfig(
        subscription="{Subscription_Key}",
        region="eastasia"
    )
    audio_config = speechsdk.AudioConfig(filename="temp_Chinese.wav")
    auto_detect_source_language_config = speechsdk.languageconfig.AutoDetectSourceLanguageConfig(
        languages=["en-US", "de-DE", "zh-CN", "fr-FR"]
    )
    speech_recognizer = speechsdk.SpeechRecognizer(
        speech_config=speech_config,
        auto_detect_source_language_config=auto_detect_source_language_config,
        audio_config=audio_config)

    done = False

    def stop_cb(evt):
        """callback that signals to stop continuous recognition upon receiving an event `evt`"""
        print(time.time(), 'CLOSING on {}'.format(evt))
        nonlocal done
        done = True

    # Connect callbacks to the events fired by the speech recognizer
    speech_recognizer.recognizing.connect(lambda evt: print(time.time(), 'RECOGNIZING: {}'.format(evt)))
    speech_recognizer.recognized.connect(lambda evt: print(time.time(), 'RECOGNIZED: {}'.format(evt)))
    speech_recognizer.session_started.connect(lambda evt: print(time.time(), 'SESSION STARTED: {}'.format(evt)))
    speech_recognizer.session_stopped.connect(lambda evt: print(time.time(), 'SESSION STOPPED {}'.format(evt)))
    speech_recognizer.canceled.connect(lambda evt: print(time.time(), 'CANCELED {}'.format(evt)))
    # stop continuous recognition on either session stopped or canceled events
    speech_recognizer.session_stopped.connect(stop_cb)
    speech_recognizer.canceled.connect(stop_cb)

    # Start continuous speech recognition
    speech_recognizer.start_continuous_recognition()
    while not done:
        time.sleep(.5)

    speech_recognizer.stop_continuous_recognition()


from_file()
