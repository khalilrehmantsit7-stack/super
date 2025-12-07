import React, { useState } from 'react';
import RecordForm from './components/RecordForm';

function App() {
    const [status, setStatus] = useState(null);
    const [firId, setFirId] = useState(null);
    const [isRecording, setIsRecording] = useState(false);

    const handleSubmit = async (data) => {
        console.log("Submitting:", data);

        // Simulate API call
        // const formData = new FormData();
        // formData.append('text', data.text);
        // formData.append('language', data.language);

        setFirId(Math.floor(Math.random() * 1000));
        setStatus('processing');

        // Poll for status in real app
        setTimeout(() => {
            setStatus('completed');
        }, 3000);
    };

    const startRecording = () => {
        setIsRecording(true);
        console.log("Recording started...");
    };

    const stopRecording = () => {
        setIsRecording(false);
        console.log("Recording stopped.");
    };

    return (
        <div className="min-h-screen bg-gray-100 p-8">
            <div className="max-w-2xl mx-auto bg-white rounded-lg shadow-md p-6">
                <h1 className="text-3xl font-bold mb-6 text-center text-blue-600">FIR-EZ</h1>

                {!firId ? (
                    <RecordForm
                        onSubmit={handleSubmit}
                        isRecording={isRecording}
                        onStartRecording={startRecording}
                        onStopRecording={stopRecording}
                    />
                ) : (
                    <div className="text-center space-y-4">
                        <h2 className="text-2xl font-semibold">FIR Status</h2>
                        <p>ID: {firId}</p>
                        <p>Status: <span className={`font-bold ${status === 'completed' ? 'text-green-600' : 'text-yellow-600'}`}>{status}</span></p>

                        {status === 'completed' && (
                            <div className="space-y-2">
                                <p className="text-sm text-gray-600">Your FIR has been processed and sent to the police station.</p>
                                <a
                                    href="#"
                                    className="inline-block bg-blue-600 text-white py-2 px-4 rounded-md hover:bg-blue-700"
                                    onClick={(e) => e.preventDefault()}
                                >
                                    Download PDF
                                </a>
                            </div>
                        )}

                        <button
                            onClick={() => { setFirId(null); setStatus(null); }}
                            className="block w-full text-blue-500 mt-4 hover:underline"
                        >
                            File Another FIR
                        </button>
                    </div>
                )}
            </div>
        </div>
    );
}

export default App;
