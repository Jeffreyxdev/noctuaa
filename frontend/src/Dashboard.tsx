import React, { useEffect, useState } from 'react';
import { getMatches } from './api';

interface Match {
    id: string;
    home: string;
    away: string;
    odds: {
        "1": number;
        "X": number;
        "2": number;
    };
}

const Dashboard: React.FC = () => {
    const [matches, setMatches] = useState<Match[]>([]);

    useEffect(() => {
        const fetchData = async () => {
            try {
                const data = await getMatches();
                setMatches(data);
            } catch (error) {
                console.error("Error fetching matches:", error);
            }
        };
        fetchData();
    }, []);

    return (
        <div className="p-8 bg-gray-900 min-h-screen text-white">
            <h1 className="text-3xl font-bold mb-6 text-purple-400">Noctua AI Dashboard</h1>
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
                {matches.map((match) => (
                    <div key={match.id} className="bg-gray-800 p-6 rounded-lg shadow-lg border border-gray-700 hover:border-purple-500 transition-colors">
                        <div className="flex justify-between items-center mb-4">
                            <h2 className="text-xl font-semibold">{match.home} vs {match.away}</h2>
                            <span className="text-sm text-gray-400">Mock League</span>
                        </div>
                        <div className="flex justify-between bg-gray-700 p-3 rounded">
                            <div className="text-center">
                                <p className="text-xs text-gray-400">1</p>
                                <p className="font-bold text-green-400">{match.odds["1"]}</p>
                            </div>
                            <div className="text-center">
                                <p className="text-xs text-gray-400">X</p>
                                <p className="font-bold text-yellow-400">{match.odds["X"]}</p>
                            </div>
                            <div className="text-center">
                                <p className="text-xs text-gray-400">2</p>
                                <p className="font-bold text-red-400">{match.odds["2"]}</p>
                            </div>
                        </div>
                        <button className="mt-4 w-full bg-purple-600 hover:bg-purple-700 text-white font-bold py-2 px-4 rounded">
                            Predict Outcome
                        </button>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default Dashboard;
