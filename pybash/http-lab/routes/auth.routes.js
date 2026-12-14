
const express = require("express");
const router = express.Router();

const {
    signup,
    signin,
    getMe,
    getUserById,
    updateBio,
     search,
     setAvatar
} = require("../controllers/auth.controller");

const authMiddleware = require("../middleware/auth.middleware");

router.post("/signup", signup);
router.post("/signin", signin);
router.get("/me", authMiddleware, getMe);
router.get("/user/:id", getUserById);
router.post("/bio", authMiddleware, updateBio);
router.get("/search", search);
router.post("/avatar", authMiddleware, setAvatar);

module.exports = router;
