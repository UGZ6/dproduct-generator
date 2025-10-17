import { useState } from 'react';
import { Button } from '@/components/ui/button.jsx';
import { Input } from '@/components/ui/input.jsx';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card.jsx';
import { Textarea } from '@/components/ui/textarea.jsx';
import { Badge } from '@/components/ui/badge.jsx';
import { Loader2 } from 'lucide-react';
import './App.css';

function App() {
  const [nicheInput, setNicheInput] = useState('Emerging Tech Icons');
  const [creativeBrief, setCreativeBrief] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleGenerateBrief = async () => {
    setIsLoading(true);
    setError(null);
    setCreativeBrief(null);

    try {
      const response = await fetch('http://localhost:5000/api/agent1/generate_brief', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ niche: nicheInput }),
      });

      const data = await response.json();

      if (response.ok) {
        setCreativeBrief(data.creative_brief);
      } else {
        setError(data.error || 'Failed to generate creative brief.');
      }
    } catch (err) {
      setError('An unexpected error occurred. Check the backend server.');
      console.error(err);
    } finally {
      setIsLoading(false);
    }
  };

  const renderBrief = () => {
    if (!creativeBrief) return null;

    return (
      <Card className="mt-8 shadow-2xl">
        <CardHeader className="bg-primary/10 border-b">
          <CardTitle className="text-2xl font-bold text-primary flex items-center">
            Creative Brief (ID: {creativeBrief.brief_id || 'N/A'})
            <Badge variant="secondary" className="ml-4 bg-green-500 hover:bg-green-600 text-white">Agent 1 Complete</Badge>
          </CardTitle>
        </CardHeader>
        <CardContent className="p-6 grid grid-cols-1 md:grid-cols-2 gap-6">
          <div>
            <h3 className="text-lg font-semibold mb-2 text-gray-700">Product Details</h3>
            <p><strong>Niche:</strong> {creativeBrief.niche}</p>
            <p><strong>Product Type:</strong> {creativeBrief.product_type}</p>
            <p><strong>Target Audience:</strong> {creativeBrief.target_audience}</p>
            <p><strong>Style/Aesthetic:</strong> {creativeBrief.style_aesthetic}</p>
            <p><strong>Target Count:</strong> {creativeBrief.product_count} items</p>
          </div>
          <div>
            <h3 className="text-lg font-semibold mb-2 text-gray-700">Market Analysis</h3>
            <p><strong>Market Gap Score:</strong> <Badge variant="outline" className="bg-yellow-100">{creativeBrief.market_gap_score}/10</Badge></p>
            <p><strong>Demand Score:</strong> <Badge variant="outline" className="bg-green-100">{creativeBrief.demand_score}/10</Badge></p>
            <p><strong>Supply Score:</strong> <Badge variant="outline" className="bg-red-100">{creativeBrief.supply_score}/10</Badge></p>
            <h3 className="text-lg font-semibold mt-4 mb-2 text-gray-700">Key Concepts</h3>
            <div className="flex flex-wrap gap-2">
              {creativeBrief.key_concepts.map((concept, index) => (
                <Badge key={index} variant="default" className="bg-blue-500 hover:bg-blue-600 text-white">{concept}</Badge>
              ))}
            </div>
            <h3 className="text-lg font-semibold mt-4 mb-2 text-gray-700">Output Formats</h3>
            <div className="flex flex-wrap gap-2">
              {creativeBrief.output_formats.map((format, index) => (
                <Badge key={index} variant="secondary">{format}</Badge>
              ))}
            </div>
          </div>
        </CardContent>
      </Card>
    );
  };

  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <Card className="max-w-4xl mx-auto shadow-xl">
        <CardHeader className="text-center">
          <CardTitle className="text-4xl font-extrabold text-gray-900">
            AI Prompt Architect System
          </CardTitle>
          <p className="text-gray-500 mt-2">Agent 1: Core Creative Brief Generator</p>
        </CardHeader>
        <CardContent className="space-y-6">
          <div className="space-y-2">
            <label htmlFor="niche-input" className="text-lg font-medium text-gray-700">
              Enter Your Product Niche:
            </label>
            <div className="flex space-x-4">
              <Input
                id="niche-input"
                type="text"
                placeholder="e.g., Cute Ghost Stickers, Emerging Tech Icons"
                value={nicheInput}
                onChange={(e) => setNicheInput(e.target.value)}
                className="flex-grow p-3 border-gray-300 focus:border-primary focus:ring-primary"
              />
              <Button 
                onClick={handleGenerateBrief} 
                disabled={isLoading || !nicheInput.trim()}
                className="px-6 py-3 text-lg font-semibold transition-all duration-300 ease-in-out"
              >
                {isLoading ? (
                  <>
                    <Loader2 className="mr-2 h-4 w-4 animate-spin" />
                    Analyzing Market...
                  </>
                ) : (
                  'Generate Brief'
                )}
              </Button>
            </div>
          </div>

          {error && (
            <div className="p-4 bg-red-100 border border-red-400 text-red-700 rounded-lg">
              <p className="font-bold">Error:</p>
              <p>{error}</p>
            </div>
          )}

          {creativeBrief && renderBrief()}
          
          <div className="pt-8 border-t mt-8 text-center text-gray-400 text-sm">
            <p>Next Agents: Agent 2 (Prompt Architect) → Agent 3 (Production) → Agent 4 (Packaging)</p>
          </div>
        </CardContent>
      </Card>
    </div>
  );
}

export default App;
