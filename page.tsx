import Header from "@/components/header"
import UploadSection from "@/components/upload-section"
import ResultsHistory from "@/components/results-history"

export default function Home() {
  return (
    <main className="min-h-screen bg-background">
      <Header />
      <div className="max-w-7xl mx-auto px-4 py-8">
        <UploadSection />
        <ResultsHistory />
      </div>
    </main>
  )
}
