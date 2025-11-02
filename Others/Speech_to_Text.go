package main

import (
        "bufio"
        "fmt"
        "os"
        "time"
        "strings"

        "github.com/Microsoft/cognitive-services-speech-sdk-go/audio"
        "github.com/Microsoft/cognitive-services-speech-sdk-go/speech"
        "github.com/Microsoft/cognitive-services-speech-sdk-go/common"
        "github.com/Microsoft/cognitive-services-speech-sdk-go/samples/helpers"
)

func sessionStartedHandler(event speech.SessionEventArgs) {
        defer event.Close()
        fmt.Println(time.Now(), "Session Started (ID=", event.SessionID, ")")
}

func sessionStoppedHandler(event speech.SessionEventArgs) {
        defer event.Close()
        fmt.Println(time.Now(), "Session Stopped (ID=", event.SessionID, ")")
}

func recognizingHandler(event speech.SpeechRecognitionEventArgs) {
        defer event.Close()
        fmt.Println(time.Now(), "Recognizing:", event.Result.Text)
        fmt.Println(time.Now(), "Detected_Language:", event.Result.Properties(common.SpeechServiceConnectionAutoDetectSourceLanguageResult, "3301"))
}

func recognizedHandler(event speech.SpeechRecognitionEventArgs) {
        defer event.Close()
        fmt.Println(time.Now(), "Recognized:", event.Result.Text)
}

func cancelledHandler(event speech.SpeechRecognitionCanceledEventArgs) {
        defer event.Close()
        fmt.Println(time.Now(), "Received a cancellation: ", event.ErrorDetails)
        fmt.Println(time.Now(), "Did you set the speech resource key and region values?")
}

func RecognizeOnceFromCompressedFile(subscription string, region string, file string) {
        var containerFormat audio.AudioStreamContainerFormat
        if strings.Contains(file, ".mulaw") {
                containerFormat = audio.MULAW
        } else if strings.Contains(file, ".alaw") {
                containerFormat = audio.ALAW
        } else if strings.Contains(file, ".mp3") {
                containerFormat = audio.MP3
        } else if strings.Contains(file, ".flac") {
                containerFormat = audio.FLAC
        } else if strings.Contains(file, ".opus") {
                containerFormat = audio.OGGOPUS
        } else {
                containerFormat = audio.ANY
        }
        format, err := audio.GetCompressedFormat(containerFormat)
        if err != nil {
                fmt.Println("Got an error: ", err)
                return
        }
        defer format.Close()
        stream, err := audio.CreatePushAudioInputStreamFromFormat(format)
        if err != nil {
                fmt.Println("Got an error: ", err)
                return
        }
        defer stream.Close()
        languageConfig, err := speech.NewAutoDetectSourceLanguageConfigFromLanguages([]string{"zh-CN", "en-US", "fr-FR", "de-DE"})
        if err != nil {
                fmt.Println("Got an error: ", err)
                return
        }
        defer stream.Close()
        audioConfig, err := audio.NewAudioConfigFromStreamInput(stream)
        if err != nil {
                fmt.Println("Got an error: ", err)
                return
        }
        defer audioConfig.Close()
        config, err := speech.NewSpeechConfigFromSubscription(subscription, region)
        if err != nil {
                fmt.Println("Got an error: ", err)
                return
        }
        defer config.Close()
        speechRecognizer, err := speech.NewSpeechRecognizerFomAutoDetectSourceLangConfig(config, languageConfig, audioConfig)
        if err != nil {
                fmt.Println("Got an error: ", err)
                return
        }
        defer speechRecognizer.Close()
        speechRecognizer.SessionStarted(func(event speech.SessionEventArgs) {
                defer event.Close()
                fmt.Println(time.Now(), "Session Started (ID=", event.SessionID, ")")
        })
        speechRecognizer.SessionStopped(func(event speech.SessionEventArgs) {
                defer event.Close()
                fmt.Println(time.Now(), "Session Stopped (ID=", event.SessionID, ")")
        })
        defer speechRecognizer.Close()
        helpers.PumpFileIntoStream(file, stream)
        speechRecognizer.SessionStarted(sessionStartedHandler)
        speechRecognizer.SessionStopped(sessionStoppedHandler)
        speechRecognizer.Recognizing(recognizingHandler)
        speechRecognizer.Recognized(recognizedHandler)
        speechRecognizer.Canceled(cancelledHandler)
        speechRecognizer.StartContinuousRecognitionAsync()
        defer speechRecognizer.StopContinuousRecognitionAsync()
        bufio.NewReader(os.Stdin).ReadBytes('\n')
}

func main() {
        subscription := "{Subscription_Key}"
        region := "southeastasia"
        file := "temp_Chinese.aac"

        RecognizeOnceFromCompressedFile(subscription, region, file)
}