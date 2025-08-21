import './App.css'

import {
	createRoutesFromElements,
	createBrowserRouter,
	Route,
} from 'react-router-dom'

import Home from './components/pages/Home/Home';
import Cart from './components/pages/Cart/Cart';
import Order from './components/pages/Order/Order';
import OrderMiddleware from './components/middlewares/OrderMiddleware/OrderMiddleware';
import Error404 from './components/pages/Error404/Error404';
<<<<<<< HEAD
import BaseMiddleware from './components/middlewares/BaseMiddleware/BaseMiddleware';

=======
import BaseMiddleware from './components/middlewares/BaseMiddleware/BaseMiddleware'
<<<<<<< HEAD
import { createCart } from './utils/cart';
>>>>>>> 7d38791 (feat(cart): ability to add items to cart in frontend)
=======

>>>>>>> 214d4d5 (refactor: slightly change structure)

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
export default router
