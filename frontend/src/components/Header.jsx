import { BrowserRouter as Router, Routes, Route, Link } from "react-router-dom";
import Cookies from 'js-cookie';


function checkCart() {
    let cart = Cookies.get('cart')

    return cart
}


function Header() {

    return (
        <>
        <header style={{backgroundColor: '#ffe0b2', flexShrink: 0}} className="block-el">
            <h2>ArtStudia</h2>
            <nav>
                <Link to='/cart' >My Cart</Link>

                {/* <a onClick={() => logout()}>Log Out</a>
                <a href='/signin'>Sign In</a> */}
            </nav>
        </header>
        </>
    )
}


export default Header
