import { BrowserRouter as Router, Routes, Route, Link } from "react-router-dom";

import './Header.css'


function Header() {

    return (
        <>
        <header style={{backgroundColor: '#ffe0b2', flexShrink: 0}} className="block-el">
            <h2><Link to={{pathname: ''}} >ArtStudia</Link></h2>
            <nav>
                <Link to='/cart' >My Cart</Link>
            </nav>
        </header>
        </>
    )
}


export default Header
