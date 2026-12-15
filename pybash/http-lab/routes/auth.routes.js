
const express = require("express");
const router = express.Router();

const {
    signup,
    signin,
    getMe,
    getUserById,
    updateBio,
     search,
     setAvatar,
getAllUsers
} = require("../controllers/auth.controller");
const isadmin = require("../middleware/role.mid.js")
const authMiddleware = require("../middleware/auth.middleware");

router.post("/signup", signup);
router.post("/signin", signin);
router.get("/me", authMiddleware, getMe);

router.get("/user/:id", getUserById);
router.post("/bio", authMiddleware, updateBio);

router.get("/search", search);

router.post("/avatar", authMiddleware, setAvatar);

router.get("/all-users", authMiddleware,isadmin, getAllUsers);




module.exports = router;
