import { useState } from 'react'
import './App.css'

import Cookies from 'js-cookie'
import {
	createRoutesFromElements,
	createBrowserRouter,
	Route,
} from 'react-router-dom'

import Header from './components/elements/Header/Header'
import Home from './components/Home';
import Cart from './components/Cart';
import Order from './components/pages/Order/Order';
import OrderMiddleware from './components/middlewares/OrderMiddleware/OrderMiddleware';
import Error404 from './components/pages/Error404/Error404';
import BaseMiddleware from './components/middlewares/BaseMiddleware/BaseMiddleware'


const router = createBrowserRouter(
	createRoutesFromElements(
		<Route path='/' element={<BaseMiddleware />}>
			<Route path='' element={<Home />}></Route>
			<Route path='cart' element={<Cart/>}></Route>
			<Route path='' element={<OrderMiddleware />}>
				<Route path='cart/order/:itemId' element={<Order />} />
			</Route>
			<Route path='*' element={<Error404 />} />
		</Route>
	)
)


export default router
