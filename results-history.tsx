"use client"

import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"

export default function ResultsHistory() {
  const recentAnalyses = [
    { id: 1, date: "2024-11-03", result: "Tumor Detected", confidence: 0.89, status: "Critical" },
    { id: 2, date: "2024-11-02", result: "No Tumor", confidence: 0.95, status: "Normal" },
    { id: 3, date: "2024-11-01", result: "Tumor Detected", confidence: 0.72, status: "Monitor" },
  ]

  return (
    <Card className="bg-card border-border">
      <CardHeader>
        <CardTitle>Recent Analyses</CardTitle>
        <CardDescription>Last 3 analysis results</CardDescription>
      </CardHeader>
      <CardContent>
        <div className="space-y-3">
          {recentAnalyses.map((item) => (
            <div key={item.id} className="flex items-center justify-between p-3 bg-muted rounded-lg">
              <div>
                <p className="text-sm font-medium text-foreground">{item.result}</p>
                <p className="text-xs text-muted-foreground">{item.date}</p>
              </div>
              <div className="flex items-center gap-4">
                <div className="text-right">
                  <p className="text-sm font-medium text-foreground">{(item.confidence * 100).toFixed(1)}%</p>
                  <p
                    className={`text-xs font-medium ${
                      item.status === "Critical"
                        ? "text-destructive"
                        : item.status === "Monitor"
                          ? "text-yellow-500"
                          : "text-green-500"
                    }`}
                  >
                    {item.status}
                  </p>
                </div>
              </div>
            </div>
          ))}
        </div>
      </CardContent>
    </Card>
  )
}
