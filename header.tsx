export default function Header() {
  return (
    <header className="border-b border-border bg-card">
      <div className="max-w-7xl mx-auto px-4 py-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold text-foreground">BrainDetect</h1>
            <p className="text-muted-foreground mt-1">Advanced Brain Tumor Detection System</p>
          </div>
          <div className="text-right text-sm text-muted-foreground">
            <p>Powered by MSCNN & Deep Learning</p>
            <p>Accuracy: 94.5%</p>
          </div>
        </div>
      </div>
    </header>
  )
}
