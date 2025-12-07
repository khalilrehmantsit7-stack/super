import React, { useState } from 'react';

const RecordForm = ({ onSubmit, isRecording, onStartRecording, onStopRecording }) => {
    const [text, setText] = useState('');
    const [language, setLanguage] = useState('en');

    const handleSubmit = (e) => {
        e.preventDefault();
        onSubmit({ text, language });
    };

    return (
        <form onSubmit={handleSubmit} className="space-y-6">
            <div>
                <label className="block text-sm font-medium text-gray-700">Language</label>
                <select
                    value={language}
                    onChange={(e) => setLanguage(e.target.value)}
                    className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border"
                >
                    <option value="en">English</option>
                    <option value="es">Spanish</option>
                    <option value="hi">Hindi</option>
                </select>
            </div>

            <div>
                <label className="block text-sm font-medium text-gray-700">Voice Input</label>
                <button
                    type="button"
                    onClick={isRecording ? onStopRecording : onStartRecording}
                    className={`mt-2 px-4 py-2 rounded-full ${isRecording ? 'bg-red-500' : 'bg-blue-500'} text-white transition-colors`}
                >
                    {isRecording ? 'Stop Recording' : 'Start Recording'}
                </button>
            </div>

            <div>
                <label className="block text-sm font-medium text-gray-700">Text Input</label>
                <textarea
                    value={text}
                    onChange={(e) => setText(e.target.value)}
                    rows="4"
                    className="mt-1 block w-full rounded-md border-gray-300 shadow-sm p-2 border"
                    placeholder="Describe the incident..."
                />
            </div>

            <button
                type="submit"
                className="w-full bg-green-600 text-white py-2 px-4 rounded-md hover:bg-green-700 transition-colors"
            >
                Submit FIR
            </button>
        </form>
    );
};

export default RecordForm;
