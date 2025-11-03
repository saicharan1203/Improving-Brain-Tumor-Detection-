"use client"

import type React from "react"

import { useState, useRef } from "react"
import { Button } from "@/components/ui/button"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import AnalysisResults from "./analysis-results"
import Image from "next/image"

interface AnalysisResult {
  tumorDetected: boolean
  confidence: number
  tumorLocation: string
  tumorArea: number
  recommendation: string
  processingTime: number
  imagePreview: string
}

export default function UploadSection() {
  const [file, setFile] = useState<File | null>(null)
  const [preview, setPreview] = useState<string | null>(null)
  const [loading, setLoading] = useState(false)
  const [result, setResult] = useState<AnalysisResult | null>(null)
  const [error, setError] = useState<string | null>(null)
  const fileInputRef = useRef<HTMLInputElement>(null)

  const handleFileChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const selectedFile = e.target.files?.[0]
    if (selectedFile) {
      setFile(selectedFile)
      setError(null)

      const reader = new FileReader()
      reader.onload = (event) => {
        setPreview(event.target?.result as string)
      }
      reader.readAsDataURL(selectedFile)
    }
  }

  const handleAnalyze = async () => {
    if (!file) {
      setError("Please select an MRI image")
      return
    }

    setLoading(true)
    setError(null)

    try {
      const formData = new FormData()
      formData.append("image", file)

      const response = await fetch("/api/analyze", {
        method: "POST",
        body: formData,
      })

      if (!response.ok) {
        throw new Error("Analysis failed")
      }

      const data = await response.json()
      setResult(data)
    } catch (err) {
      setError("Failed to analyze image. Please try again.")
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleDragOver = (e: React.DragEvent) => {
    e.preventDefault()
    e.stopPropagation()
  }

  const handleDrop = (e: React.DragEvent) => {
    e.preventDefault()
    e.stopPropagation()
    const droppedFile = e.dataTransfer.files?.[0]
    if (droppedFile) {
      const event = {
        target: { files: [droppedFile] },
      } as unknown as React.ChangeEvent<HTMLInputElement>
      handleFileChange(event)
    }
  }

  if (result) {
    return <AnalysisResults result={result} onReset={() => setResult(null)} />
  }

  return (
    <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
      <Card className="bg-card border-border">
        <CardHeader>
          <CardTitle>Upload MRI Image</CardTitle>
          <CardDescription>Select a brain MRI scan for analysis</CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div
            onDragOver={handleDragOver}
            onDrop={handleDrop}
            className="border-2 border-dashed border-border rounded-lg p-8 text-center hover:border-primary/50 transition-colors cursor-pointer"
            onClick={() => fileInputRef.current?.click()}
          >
            <input ref={fileInputRef} type="file" accept="image/*" onChange={handleFileChange} className="hidden" />
            <div className="space-y-2">
              <p className="text-2xl">📁</p>
              <p className="text-foreground font-medium">Drag and drop your MRI image</p>
              <p className="text-sm text-muted-foreground">or click to browse</p>
              <p className="text-xs text-muted-foreground mt-2">Supported: JPG, PNG, DICOM</p>
            </div>
          </div>

          {preview && (
            <div className="relative w-full h-64 bg-muted rounded-lg overflow-hidden">
              <Image src={preview || "/placeholder.svg"} alt="MRI preview" fill className="object-cover" />
            </div>
          )}

          {file && (
            <div className="bg-muted p-3 rounded-lg">
              <p className="text-sm text-foreground">
                <span className="font-medium">Selected:</span> {file.name}
              </p>
            </div>
          )}

          {error && (
            <div className="bg-destructive/10 border border-destructive text-destructive-foreground p-3 rounded-lg text-sm">
              {error}
            </div>
          )}

          <Button onClick={handleAnalyze} disabled={!file || loading} className="w-full" size="lg">
            {loading ? "Analyzing..." : "Analyze Image"}
          </Button>
        </CardContent>
      </Card>

      <Card className="bg-card border-border">
        <CardHeader>
          <CardTitle>System Information</CardTitle>
          <CardDescription>Model specifications</CardDescription>
        </CardHeader>
        <CardContent>
          <div className="space-y-4">
            <div>
              <p className="text-sm text-muted-foreground">Model Architecture</p>
              <p className="text-foreground font-medium">MSCNN + Skull Stripping</p>
            </div>
            <div>
              <p className="text-sm text-muted-foreground">Input Processing</p>
              <p className="text-foreground font-medium">Preprocessing + Normalization</p>
            </div>
            <div>
              <p className="text-sm text-muted-foreground">Output Classification</p>
              <p className="text-foreground font-medium">CNN + RNN Analysis</p>
            </div>
            <div className="bg-muted p-3 rounded-lg">
              <p className="text-xs text-muted-foreground mb-2">Detection Classes</p>
              <div className="space-y-1 text-sm">
                <p className="text-foreground">• Benign Tumor</p>
                <p className="text-foreground">• Malignant Tumor</p>
                <p className="text-foreground">• No Tumor</p>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}
