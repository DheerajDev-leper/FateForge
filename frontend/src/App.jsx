import { BrowserRouter as Router, Routes, Route } from "react-router-dom"
import StoryLoader from "./components/StoryLoader"
import StoryGenerator from "./components/StoryGenerator"
import "./App.css"

function App() {

  return (
    <>
      <Router>
        <div>
          <header><h1>FateForge</h1></header>
          <main>
            <Routes>
              <Route path={"/story/:id"} element={<StoryLoader></StoryLoader>}></Route>
              <Route path={"/"} element={<StoryGenerator />}/>
            </Routes>
          </main>
        </div>
      </Router>
    </>
  )
}

export default App
