

function isadmin(req,res,next){
    
       if (req.user.role !== "admin"){
    
       return res.status(403).json({

         success: false,
         msg : "acess dened only admins can acess.."
       })
   }
    next()
}
module.exports = isadmin;
