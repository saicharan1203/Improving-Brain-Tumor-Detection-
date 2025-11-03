"use client"

import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import Image from "next/image"

interface AnalysisResultsProps {
  result: {
    tumorDetected: boolean
    confidence: number
    tumorLocation: string
    tumorArea: number
    recommendation: string
    processingTime: number
    imagePreview: string
  }
  onReset: () => void
}

export default function AnalysisResults({ result, onReset }: AnalysisResultsProps) {
  const confidenceColor =
    result.confidence > 0.8 ? "text-destructive" : result.confidence > 0.5 ? "text-yellow-500" : "text-green-500"

  return (
    <div className="space-y-6 mb-8">
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <Card className="bg-card border-border lg:col-span-2">
          <CardHeader>
            <CardTitle>Analysis Results</CardTitle>
            <CardDescription>Detailed tumor detection report</CardDescription>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="relative w-full h-96 bg-muted rounded-lg overflow-hidden">
              <Image src={result.imagePreview || "/placeholder.svg"} alt="Analyzed MRI" fill className="object-cover" />
            </div>

            <div className="grid grid-cols-2 gap-4">
              <div className="bg-muted p-4 rounded-lg">
                <p className="text-sm text-muted-foreground mb-1">Tumor Status</p>
                <p className={`text-lg font-bold ${result.tumorDetected ? "text-destructive" : "text-green-500"}`}>
                  {result.tumorDetected ? "Detected" : "Not Detected"}
                </p>
              </div>
              <div className="bg-muted p-4 rounded-lg">
                <p className="text-sm text-muted-foreground mb-1">Confidence</p>
                <p className={`text-lg font-bold ${confidenceColor}`}>{(result.confidence * 100).toFixed(1)}%</p>
              </div>
            </div>

            {result.tumorDetected && (
              <>
                <div className="grid grid-cols-2 gap-4">
                  <div className="bg-muted p-4 rounded-lg">
                    <p className="text-sm text-muted-foreground mb-1">Location</p>
                    <p className="text-foreground font-medium">{result.tumorLocation}</p>
                  </div>
                  <div className="bg-muted p-4 rounded-lg">
                    <p className="text-sm text-muted-foreground mb-1">Affected Area</p>
                    <p className="text-foreground font-medium">{result.tumorArea.toFixed(2)} mm²</p>
                  </div>
                </div>

                <div className="bg-destructive/10 border border-destructive rounded-lg p-4">
                  <p className="text-sm text-muted-foreground mb-2">Recommendation</p>
                  <p className="text-foreground">{result.recommendation}</p>
                </div>
              </>
            )}

            <div className="text-xs text-muted-foreground">Processing time: {result.processingTime.toFixed(2)}s</div>
          </CardContent>
        </Card>

        <Card className="bg-card border-border">
          <CardHeader>
            <CardTitle>Report Summary</CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div>
              <p className="text-sm text-muted-foreground mb-2">Detection Status</p>
              <div
                className={`px-3 py-2 rounded-lg text-sm font-medium ${
                  result.tumorDetected ? "bg-destructive/10 text-destructive" : "bg-green-500/10 text-green-500"
                }`}
              >
                {result.tumorDetected ? "⚠️ Tumor Detected" : "✓ No Tumor Detected"}
              </div>
            </div>

            <div>
              <p className="text-sm text-muted-foreground mb-2">Confidence Level</p>
              <div className="w-full bg-muted rounded-full h-2">
                <div
                  className={`h-2 rounded-full ${
                    result.confidence > 0.8
                      ? "bg-destructive"
                      : result.confidence > 0.5
                        ? "bg-yellow-500"
                        : "bg-green-500"
                  }`}
                  style={{ width: `${result.confidence * 100}%` }}
                />
              </div>
            </div>

            <div className="bg-muted p-3 rounded-lg">
              <p className="text-xs text-muted-foreground mb-2">Next Steps</p>
              <ul className="text-sm text-foreground space-y-1">
                <li>• Consult with radiologist</li>
                <li>• Review full patient history</li>
                <li>• Consider additional imaging</li>
              </ul>
            </div>

            <Button onClick={onReset} variant="outline" className="w-full bg-transparent">
              Analyze Another Image
            </Button>
          </CardContent>
        </Card>
      </div>
    </div>
  )
}
